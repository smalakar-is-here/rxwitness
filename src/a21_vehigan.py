# PREREG A21: VehiGAN (shahriar0651/VehiGAN) as a sender-stream baseline on VeReMi NextGen. Runs after rxw_core.py.
# Unchanged: their generator, discriminator, WGAN-GP class, loss functions and optimiser settings (get_gan_model.py).
# Ported: the data loader. Their 12 features are built from NextGen sender streams.
# Port adjustments, documented:
#   - Keras 2 comes from the tf_keras package, aliased as `keras`;
#   - the time-chunk gap is 1.5 x the median beacon interval (theirs: 0.15 s at 10 Hz);
#   - yaw rate = wrapped heading difference / dt, since NextGen has no yaw-rate field;
#   - a Python 3.12 shim casts tf_keras's float randint bounds to int (seed draws only).
import sys, types, importlib, urllib.request
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
if os.path.isdir("/kaggle"):   # Kaggle image: make sure tf_keras matches the installed TensorFlow
    import importlib.util, subprocess
    if importlib.util.find_spec("tf_keras") is None:
        import tensorflow as _tf
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", f"tf_keras~={'.'.join(_tf.__version__.split('.')[:2])}.0"], check=True)
import tf_keras; sys.modules["keras"] = tf_keras
import random as _rnd   # Python 3.12 rejects float bounds in randint; tf_keras 2.17 passes 1e9 (seed draws only)
_ri = _rnd.Random.randint; _rnd.Random.randint = lambda self, a, b: _ri(self, int(a), int(b)); _rnd.randint = _rnd._inst.randint
import tensorflow as tf
COMMIT = os.environ.get("A21_COMMIT", "HEAD")
_loc = os.environ.get("A21_LOCAL", "")
src = open(_loc).read() if _loc and os.path.exists(_loc) else urllib.request.urlopen(f"https://raw.githubusercontent.com/shahriar0651/VehiGAN/{COMMIT}/src/models/get_models/get_gan_model.py", timeout=60).read().decode()
open(f"{OUT}/get_gan_model.py", "w").write(src); sys.path.insert(0, OUT)
import get_gan_model as VG
log("A21 VehiGAN model code sha256", hashlib.sha256(src.encode()).hexdigest()[:16], "tf", tf.__version__, "gpus", tf.config.list_physical_devices("GPU"))
SEEDS = [int(s) for s in os.environ.get("RXW_SEEDS", "0,1,2").split(",")]
SCEN = os.environ.get("RXW_SCEN", "highway_2")
ATTS = os.environ.get("A21_ATTACKS", "constantPositionOffset,randomPositionOffset,positionMirroring,suddenStop,constantSpeedOffset").split(",")
LAYERS = [int(x) for x in os.environ.get("A21_LAYERS", "3,4,5").split(",")]
NOISE = [int(x) for x in os.environ.get("A21_NOISE", "8,16,32,48,64").split(",")]
ONLY = [x for x in os.environ.get("A21_ONLY", "").split(",") if x]   # optional subset "L:noise,..." to train in this process
EPOCHS = int(os.environ.get("A21_EPOCHS", "25")); WIN = 10; BATCH = 128; LR = 0.001
FEATS = ['speed_x', 'del_pos_x', 'speed_y', 'del_pos_y', 'accel_x', 'del_speed_x', 'accel_y', 'del_speed_y',
         'del_heading_x', 'yaw_rate_x', 'del_heading_y', 'yaw_rate_y']
os.makedirs(f"{OUT}/results", exist_ok=True)
def ecdf(ref):
    r = np.sort(np.asarray(ref, float)); return lambda x: np.searchsorted(r, np.asarray(x, float), side="right") / max(len(r), 1)

def features(T):
    T = T.sort_values(["folder", "sender", "sendTime"]).reset_index(drop=True)
    th = np.radians(T.hed.values.astype(float)); c, s = np.cos(th), -np.sin(th)   # their (-1)^i sign: x uses +cos, y uses -sin
    g = T.groupby(["folder", "sender"], sort=False)
    dt = g.sendTime.diff().values
    med = np.nanmedian(dt[dt > 0]) if np.any(dt > 0) else 1.0
    chunk = (np.isnan(dt) | (dt > 1.5 * med)).astype(int); T["chunk"] = g.cumcount() * 0 + np.cumsum(chunk)
    dth = np.angle(np.exp(1j * (th - np.r_[np.nan, th[:-1]]))); dts = np.r_[np.nan, np.diff(T.sendTime.values)]
    yaw = np.where(chunk == 1, 0.0, dth / np.maximum(dts, 1e-3))
    F = pd.DataFrame({"speed_x": T.spd * c, "speed_y": T.spd * s, "accel_x": T.acl * c, "accel_y": T.acl * s,
                      "heading_x": th * c, "heading_y": th * s, "yaw_rate_x": yaw * c, "yaw_rate_y": yaw * s,
                      "pos_x": T.px, "pos_y": T.py, "chunk": T.chunk})
    gc = F.groupby("chunk", sort=False)
    for a, b in [("del_pos_x", "pos_x"), ("del_pos_y", "pos_y"), ("del_speed_x", "speed_x"), ("del_speed_y", "speed_y"),
                 ("del_heading_x", "heading_x"), ("del_heading_y", "heading_y")]:
        F[a] = gc[b].diff(); F[a] = F.groupby("chunk")[a].bfill().fillna(0.0)
    return T, F

def windows(F, T):
    """Rolling windows of WIN messages inside a chunk. Each window is attached to its last message.
    Window label = max over the window (any attack message)."""
    X = F[FEATS].values.astype(np.float32); ch = F.chunk.values; y = T.y.values.astype(int)
    pos = F.groupby("chunk").cumcount().values; end = np.where(pos >= WIN - 1)[0]
    idx = end[:, None] - np.arange(WIN - 1, -1, -1)[None, :]
    lab = y[idx].max(1)
    return X[idx], end, lab

rows = []
for att in ATTS:
    R = parse_ng(dl(19665762, f"InTAS_{SCEN}_{att}.zip"), None); T0 = build_transmissions(R); del R
    T, F = features(T0)
    Xw, end, lab = windows(F, T); fold = T.folder.values[end]
    tr = (fold == "Train") & (lab == 0); va = (fold == "Validation") & (lab == 0); te = fold == "Test"
    lo = Xw[tr].reshape(-1, len(FEATS)).min(0); hi = Xw[tr].reshape(-1, len(FEATS)).max(0)   # their MinMaxScaler, fit on training
    Xs = np.clip((Xw - lo) / np.maximum(hi - lo, 1e-9), -1, 2)[..., None]
    log("A21", SCEN, att, "windows", len(Xw), "train", int(tr.sum()), "val", int(va.sum()), "test", int(te.sum()), "test attack", int(lab[te].sum()))
    MD = f"{OUT}/results/a21_models"; os.makedirs(MD, exist_ok=True)
    np.savez_compressed(f"{MD}/{SCEN}_{att}_meta.npz", yt=lab[te], veh=T.sender.values[end][te].astype(str))
    for seed in SEEDS:
        ens_te = []; ens_va = []
        for L in LAYERS:
            for nz in NOISE:
                mf = f"{MD}/{SCEN}_{att}_s{seed}_L{L}_n{nz}.npz"
                if os.path.exists(mf):
                    z = np.load(mf); ens_va.append(z["va"]); ens_te.append(z["te"]); continue
                if ONLY and f"{L}:{nz}" not in ONLY: continue
                tf.keras.utils.set_random_seed(seed * 1000 + L * 100 + nz)   # per-model seed, so any split of the work reproduces
                g = VG.get_G(nz, L, WIN); d = VG.get_D(WIN, len(FEATS), L)
                w = VG.WGAN(discriminator=d, generator=g, latent_dim=nz, discriminator_extra_steps=3)
                w.compile(d_optimizer=tf_keras.optimizers.Adam(learning_rate=LR, beta_1=0.5, beta_2=0.9),
                          g_optimizer=tf_keras.optimizers.Adam(learning_rate=LR, beta_1=0.5, beta_2=0.9),
                          g_loss_fn=VG.generator_loss, d_loss_fn=VG.discriminator_loss)
                w.fit(Xs[tr], batch_size=BATCH, epochs=EPOCHS, verbose=0)
                sv = -d.predict(Xs[va], batch_size=4096, verbose=0).ravel(); st = -d.predict(Xs[te], batch_size=4096, verbose=0).ravel()
                Fv = ecdf(sv); ens_va.append(Fv(sv)); ens_te.append(Fv(st))
                np.savez_compressed(mf, va=ens_va[-1].astype(np.float32), te=ens_te[-1].astype(np.float32))
                log("A21", SCEN, att, "seed", seed, "L", L, "noise", nz, "done")
                tf_keras.backend.clear_session()
        if len(ens_te) < len(LAYERS) * len(NOISE): continue          # ensemble incomplete here: scored later by combine
        s_va = np.mean(ens_va, 0); s_te = np.mean(ens_te, 0); thr = np.quantile(s_va, 0.99)
        yt = lab[te]; veh = T.sender.values[end][te]
        r = eval_scores(yt, s_te, thr, veh, n_boot=int(os.environ.get("RXW_NBOOT", "1000")), seed=seed)
        r.update(dict(scen=SCEN, family=f"dataset:{att}", method="vehigan", seed=seed, n_models=len(ens_te), epochs=EPOCHS,
                      n_train_windows=int(tr.sum())))
        rows.append(r); pd.DataFrame(rows).to_csv(f"{OUT}/results/{SCEN}_a21_vehigan.csv", index=False)
        log("A21", SCEN, att, "seed", seed, "AUROC", round(r["auroc"], 4), "TPR", round(r["tpr"], 4), "FPR", round(r["fpr"], 4))
log("A21 DONE")
