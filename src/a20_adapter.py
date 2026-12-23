# PREREG A20 adapter: the only change to the authors' step5b_train_model.py.
# After their prediction, also save the class probabilities on the evaluation rows and on their
# held-out validation half (split == 1 & ~half), with the row indices. Training, early stopping
# and model selection are untouched. Usage: python a20_adapter.py <repo>/pipeline/step5b_train_model.py
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
anchor = '        np.save(os.path.join(args.out, tag + "_pred.npy"), pred.astype(np.int8))\n'
add = anchor + (
    '        # --- A20 adapter (RxWitness PREREG): save P(class) on eval rows and on the validation dev half ---\n'
    '        g_ = classes.index(0)\n'
    '        rows_vd = np.where((split == 1) & ~half)[0]\n'
    '        proba_vd = predict(model, data, torch.from_numpy(rows_vd).to(device), args)\n'
    '        np.savez_compressed(os.path.join(args.out, tag + "_a20_proba.npz"), classes=np.array(classes),\n'
    '                            genuine_index=g_, rows_eval=rows_eval, p_eval=np.asarray(proba, np.float32),\n'
    '                            y_eval=yt, rows_valdev=rows_vd, p_valdev=np.asarray(proba_vd, np.float32),\n'
    '                            y_valdev=y_np[rows_vd])\n'
)
assert s.count(anchor) == 1, "anchor not found exactly once"
assert "A20 adapter" not in s, "already patched"
open(p, "w", encoding="utf-8").write(s.replace(anchor, add))
print("patched", p)
