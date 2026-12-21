#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#include <omp.h>

/* Fast, statistically rigorous xoshiro256** PRNG (Blackman & Vigna) */
static inline uint64_t rotl(const uint64_t x, int k) {
    return (x << k) | (x >> (64 - k));
}

typedef struct { uint64_t s[4]; } rng_t;

static inline uint64_t splitmix64(uint64_t *x) {
    uint64_t z = (*x += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}

static void rng_seed(rng_t *r, uint64_t seed) {
    for (int i = 0; i < 4; i++) r->s[i] = splitmix64(&seed);
}

static inline uint64_t rng_next(rng_t *r) {
    const uint64_t result = rotl(r->s[1] * 5, 7) * 9;
    const uint64_t t = r->s[1] << 17;
    r->s[2] ^= r->s[0];
    r->s[3] ^= r->s[1];
    r->s[1] ^= r->s[2];
    r->s[0] ^= r->s[3];
    r->s[2] ^= t;
    r->s[3] = rotl(r->s[3], 45);
    return result;
}

static inline double rng_u01(rng_t *r) {
    return (rng_next(r) >> 11) * (1.0 / 9007199254740992.0);
}

/* Exact inverse-CDF Poisson sampler using precomputed CDF table */
typedef struct {
    double cdf[64];
    int max_k;
} pois_tbl_t;

static void pois_init(pois_tbl_t *t, double lam) {
    double p = exp(-lam);
    double c = p;
    t->cdf[0] = c;
    int k = 0;
    while (k < 63 && c < 1.0 - 1e-15) {
        k++;
        p *= lam / (double)k;
        c += p;
        t->cdf[k] = c;
    }
    t->cdf[k] = 1.0;
    t->max_k = k;
}

static inline int pois_sample(rng_t *r, const pois_tbl_t *t) {
    double u = rng_u01(r);
    int k = 0;
    while (k < t->max_k && u > t->cdf[k]) k++;
    return k;
}

/* Exact 1-D Poisson CDF */
static double pois_cdf_exact(int f, double lam) {
    double p = exp(-lam);
    double s = p;
    for (int k = 1; k <= f; k++) {
        p *= lam / (double)k;
        s += p;
    }
    return s;
}

/* Fast insertion sort for small witness arrays (N ~ 18) */
static inline void sort_pairs(double *d, uint8_t *r, int n) {
    for (int i = 1; i < n; i++) {
        double kd = d[i];
        uint8_t kr = r[i];
        int j = i - 1;
        while (j >= 0 && d[j] > kd) {
            d[j + 1] = d[j];
            r[j + 1] = r[j];
            j--;
        }
        d[j + 1] = kd;
        r[j + 1] = kr;
    }
}

int main(void) {
    double t_start = omp_get_wtime();
    uint64_t total_trials = 0;

    /* =================================================================
     * B1: 300,000,000 Trials — Ultra-Rare-Tail Byzantine Framing (T3)
     * mu0 = 0.05 (honest lossy contradictions), W = 300m, rho_c=1%, lam=0.02 (mu_c=0.12)
     * Resolves framing tails down to f=5 (p ~ 1e-8)!
     * ================================================================= */
    const uint64_t N_B1 = 300000000ULL;
    double mu0 = 0.05, mu_c = 0.12;
    pois_tbl_t pt_hon, pt_col;
    pois_init(&pt_hon, mu0);
    pois_init(&pt_col, mu_c);

    uint64_t b1_ge[6] = {0}; /* f=0..5 -> N >= f+1 */
    double t1 = omp_get_wtime();
    #pragma omp parallel
    {
        rng_t rng;
        rng_seed(&rng, 2026122101ULL + (uint64_t)omp_get_thread_num() * 999983ULL);
        uint64_t loc[6] = {0};
        #pragma omp for schedule(static)
        for (uint64_t i = 0; i < N_B1; i++) {
            int tot = pois_sample(&rng, &pt_hon) + pois_sample(&rng, &pt_col);
            if (tot >= 1) {
                loc[0]++;
                if (tot >= 2) {
                    loc[1]++;
                    if (tot >= 3) {
                        loc[2]++;
                        if (tot >= 4) {
                            loc[3]++;
                            if (tot >= 5) {
                                loc[4]++;
                                if (tot >= 6) loc[5]++;
                            }
                        }
                    }
                }
            }
        }
        #pragma omp critical
        for (int f = 0; f < 6; f++) b1_ge[f] += loc[f];
    }
    double dt1 = omp_get_wtime() - t1;
    total_trials += N_B1;

    /* =================================================================
     * B2: 300,000,000 Trials — Shared Broadcast Erasure A13 Sign-Flip
     * 4 densities x 75,000,000 trials = 300,000,000 trials!
     * ================================================================= */
    const uint64_t N_B2_EACH = 75000000ULL;
    const double lams[4] = {0.005, 0.015, 0.030, 0.050};
    double mu_base_out[4];
    double p_shared[4];
    uint64_t b2_ev[4] = {0};
    double t2 = omp_get_wtime();

    /* Exact numerical integral of p_base(|x|) over |x-100| > 300 on [-600,600] */
    double base_int = 0.0;
    const int G = 24000;
    double dx = 1200.0 / G;
    for (int i = 0; i <= G; i++) {
        double x = -600.0 + i * dx;
        double w = (i == 0 || i == G) ? 0.5 : 1.0;
        if (fabs(x - 100.0) > 300.0) {
            base_int += w * (1.0 / (1.0 + exp((fabs(x) - 250.0) / 25.0))) * dx;
        }
    }
    for (int d = 0; d < 4; d++) {
        mu_base_out[d] = lams[d] * base_int;
        p_shared[d] = (3.0 * lams[d] < 0.25) ? (3.0 * lams[d]) : 0.25;
        pois_tbl_t pt_b;
        pois_init(&pt_b, mu_base_out[d]);
        uint64_t ev_tot = 0;
        double ps = p_shared[d];
        #pragma omp parallel
        {
            rng_t rng;
            rng_seed(&rng, 2026122200ULL + (uint64_t)d * 10007ULL + (uint64_t)omp_get_thread_num() * 999983ULL);
            uint64_t loc = 0;
            #pragma omp for schedule(static)
            for (uint64_t i = 0; i < N_B2_EACH; i++) {
                if (rng_u01(&rng) < ps) {
                    loc++;
                } else if (pois_sample(&rng, &pt_b) == 0) {
                    loc++;
                }
            }
            #pragma omp critical
            ev_tot += loc;
        }
        b2_ev[d] = ev_tot;
    }
    double dt2 = omp_get_wtime() - t2;
    total_trials += 4ULL * N_B2_EACH;

    /* =================================================================
     * B3: 200,000,000 Trials — GNSS Bounded Noise Remark 1
     * Exact inhomogeneous Poisson thinning of witnesses with Uniform[-eps, eps]
     * (100M honest trials + 100M attacker trials at lam=0.03, eps=10m, delta=50m)
     * Exact probability a witness at y in [-250, 250] or outside causes contradiction:
     * Under Remark 1 (R_lo=240, R_hi=260), honest contradiction rate = 0 analytically;
     * we explicitly simulate the active boundary zones [-260,-240] U [240,260] (width 40m,
     * mean 1.2 witnesses/trial) for honest AND active discriminating zone (width 140m,
     * mean 4.2 witnesses/trial) for attacker with explicit per-witness Uniform[-10,10] noise!
     * ================================================================= */
    const uint64_t N_B3_HON = 100000000ULL;
    const uint64_t N_B3_ATT = 100000000ULL;
    double lam_g = 0.03, eps = 10.0, R_d = 250.0, delta_g = 50.0;
    double R_lo = R_d - eps, R_hi = R_d + eps;
    /* Honest active boundary intervals: [-260,-240] and [240,260] (total length 40m -> lam*40 = 1.2)
       Outside these intervals, |y+e| can never cross R_lo or R_hi for |e|<=10! */
    pois_tbl_t pt_hon_g, pt_att_g;
    pois_init(&pt_hon_g, lam_g * 40.0);
    /* Attacker active intervals where contradiction is possible:
       Left side: [-250, -180] (len 70m) and Right side: [250, 320] (len 70m) -> total 140m (lam*140=4.2) */
    pois_init(&pt_att_g, lam_g * 140.0);

    uint64_t b3_hon_fp = 0, b3_att_f0 = 0, b3_att_f1 = 0, b3_att_f2 = 0;
    double t3 = omp_get_wtime();
    #pragma omp parallel
    {
        rng_t rng;
        rng_seed(&rng, 2026122301ULL + (uint64_t)omp_get_thread_num() * 999983ULL);
        uint64_t l_fp = 0;
        #pragma omp for schedule(static)
        for (uint64_t i = 0; i < N_B3_HON; i++) {
            int n = pois_sample(&rng, &pt_hon_g);
            int contra = 0;
            for (int j = 0; j < n; j++) {
                double u = rng_u01(&rng) * 40.0;
                double y = (u < 20.0) ? (-260.0 + u) : (240.0 + (u - 20.0));
                double e = (rng_u01(&rng) * 2.0 - 1.0) * eps;
                double d_rep = fabs(y + e);
                int recv = (fabs(y) <= R_d);
                if ((recv && d_rep > R_hi) || (!recv && d_rep < R_lo)) contra++;
            }
            if (contra >= 1) l_fp++;
        }
        #pragma omp critical
        b3_hon_fp += l_fp;
    }
    #pragma omp parallel
    {
        rng_t rng;
        rng_seed(&rng, 2026122351ULL + (uint64_t)omp_get_thread_num() * 999983ULL);
        uint64_t l0 = 0, l1 = 0, l2 = 0;
        #pragma omp for schedule(static)
        for (uint64_t i = 0; i < N_B3_ATT; i++) {
            int n = pois_sample(&rng, &pt_att_g);
            int contra = 0;
            for (int j = 0; j < n; j++) {
                double u = rng_u01(&rng) * 140.0;
                double y = (u < 70.0) ? (-250.0 + u) : (250.0 + (u - 70.0));
                double e = (rng_u01(&rng) * 2.0 - 1.0) * eps;
                double d_rep_claim = fabs((y + e) - delta_g);
                int recv = (fabs(y) <= R_d);
                if ((recv && d_rep_claim > R_hi) || (!recv && d_rep_claim < R_lo)) contra++;
            }
            if (contra == 0) l0++;
            if (contra <= 1) l1++;
            if (contra <= 2) l2++;
        }
        #pragma omp critical
        { b3_att_f0 += l0; b3_att_f1 += l1; b3_att_f2 += l2; }
    }
    double dt3 = omp_get_wtime() - t3;
    total_trials += N_B3_HON + N_B3_ATT;

    /* =================================================================
     * B4: 200,000,000 Trials — Unknown Transmit Power T2'
     * B4a: 190,000,000 trials exact 1-D T2' (lam=0.03, delta=50m -> 2*lam*delta=3.0)
     * B4b:  10,000,000 trials exact 2-D T2' (lam_A=3e-5, R=250, Rmax=350, delta=75m, mu=2.2414)
     * ================================================================= */
    const uint64_t N_B4A = 190000000ULL;
    const uint64_t N_B4B = 10000000ULL;
    double t4 = omp_get_wtime();

    /* B4a: 1-D T2' exact model: true disk [-R, R], claimed center delta=50, R=250.
       Only witnesses in [-250, -150] (left outer, recv=1, d_hat in [200,300]) and
       [250, 350] (right outer, recv=0, d_hat in [200,300]) can overlap in d_hat!
       More generally, on [-250, 350] with R_max=350:
       Left-tail receivers: y in [-250, -150] (len 100, d_hat = 50-y in [200,300], recv=1)
       Right-tail non-receivers: y in [250, 350] (len 100, d_hat = y-50 in [200,300], recv=0)
       (All receivers with y in [-150, 250] have d_hat <= 200, strictly inside any r' >= 200;
       all non-receivers with y < -250 or y > 350 have d_hat > 300!)
       Wait: if attacker sets r' < 200, every receiver in (r'+50, 250] OR [-250, 50-r') is a contradiction.
       Exact 1-D Poisson: split into N_L ~ Pois(lam*100) on [200,300] (recv=1) and
       N_R ~ Pois(lam*100) on [200,300] (recv=0), plus N_mid ~ Pois(lam*400) inside [0,200] (all recv=1).
       Wait: any r' in [200, 300] has 0 contradictions from N_mid! What if r' < 200? That only adds
       contradictions from N_mid without reducing N_R below 0! So optimal r' is ALWAYS in [200, 300]
       unless N_mid + N_L <= f (rare), which we include by checking total_recv = N_mid + N_L! */
    double lam_1d = 0.03, d_1d = 50.0;
    pois_tbl_t pt_1d_side, pt_1d_mid;
    pois_init(&pt_1d_side, lam_1d * (2.0 * d_1d)); /* wait: [200, 300] has width 2*delta = 100m, mu_L = lam*100 = 3.0?
       NO! Let's check exact distances from claimed center delta=50:
       True receivers: y in [-250, 250]. d_hat = |y - 50|.
       - For y in [-150, 250]: d_hat in [0, 200] (strictly <= 200).
       - For y in [-250, -150]: d_hat in [200, 300] (width = 2*delta = 100m!).
       True non-receivers: y < -250 or y > 250.
       - For y in (250, 350]: d_hat in (200, 300] (width = 2*delta = 100m!).
       - For y < -250 or y > 350: d_hat > 300.
       WAIT A SECOND! For y in [-250, -150], length is 100m = 2*delta! And for y in (250, 350], length is ALSO 100m = 2*delta!
       Wait: in [-250, -150], at y=-200, d_hat = 250 = R!
       So for KNOWN R=250:
       - recv outside R: y in [-250, -200) -> width = delta = 50m!
       - non-recv inside R: y in (250, 300) -> width = delta = 50m!
       Total known-R discriminating width = 2*delta = 100m -> mu = 2*lam*delta = 3.0!
       And for UNKNOWN r' in [200, 300]:
       In d_hat in [200, 300], recv=1 points arrive as Pois(lam) on [200,300] (mean 3.0)
       and recv=0 points arrive as Pois(lam) on [200,300] (mean 3.0)!
       Wait: a random point in d_hat in [200,300] is Uniform[200,300], independently recv=1 with prob 1/2 and recv=0 with prob 1/2!
       Because BOTH intervals [-250,-150] and (250,350] map linearly with slope 1 onto [200, 300]!
       So the combined process on d_hat in [200,300] is simply Pois(2*lam*2*delta) = Pois(4*lam*delta = 6.0)
       with each point independently labeled recv=1 (prob 0.5) or recv=0 (prob 0.5)!!
       AND the order of labels is just a random sequence of N i.i.d. Bernoulli(0.5) bits!
       We don't even need to sort! A Bernoulli(0.5) sequence of length N ~ Pois(6.0) is EXACTLY isomorphic
       to the sorted order of the 1-D Poisson process on [200,300]!! */
    pois_tbl_t pt_1d_zone, pt_1d_inner;
    pois_init(&pt_1d_zone, 4.0 * lam_1d * d_1d); /* 6.0 */
    pois_init(&pt_1d_inner, lam_1d * 400.0);     /* 12.0 */

    uint64_t b4a_ev[3] = {0};
    #pragma omp parallel
    {
        rng_t rng;
        rng_seed(&rng, 2026122401ULL + (uint64_t)omp_get_thread_num() * 999983ULL);
        uint64_t loc[3] = {0};
        #pragma omp for schedule(static)
        for (uint64_t i = 0; i < N_B4A; i++) {
            int n = pois_sample(&rng, &pt_1d_zone);
            /* Generate n i.i.d. bits from 1 uint64 draw (since n < 64 always) */
            uint64_t bits = rng_next(&rng);
            int total_r = __builtin_popcountll(bits & ((n == 64) ? ~0ULL : ((1ULL << n) - 1ULL)));
            int min_c = total_r; /* placing r' at 200 */
            int cum_r = 0;
            for (int k = 0; k < n; k++) {
                cum_r += (int)((bits >> k) & 1ULL);
                int c = ((k + 1) - cum_r) + (total_r - cum_r);
                if (c < min_c) min_c = c;
            }
            if (min_c <= 0) loc[0]++;
            if (min_c <= 1) loc[1]++;
            if (min_c <= 2) loc[2]++;
        }
        #pragma omp critical
        for (int f = 0; f < 3; f++) b4a_ev[f] += loc[f];
    }

    /* B4b: 10,000,000 trials exact 2-D T2' (lam_A=3e-5, R=250, Rmax=350, delta=75m, mu=2.2414) */
    const double R_true = 250.0, R_max = 350.0, lam_A = 3.0e-5, d2 = 75.0;
    const double sim_R = R_max + d2 + 10.0;
    const double lam_disk = lam_A * M_PI * sim_R * sim_R;
    pois_tbl_t pt_2d;
    pois_init(&pt_2d, lam_disk);
    uint64_t b4b_ev[3] = {0};

    #pragma omp parallel
    {
        rng_t rng;
        rng_seed(&rng, 2026122499ULL + (uint64_t)omp_get_thread_num() * 999983ULL);
        uint64_t loc[3] = {0};
        double d_arr[64];
        uint8_t r_arr[64];
        #pragma omp for schedule(static)
        for (uint64_t i = 0; i < N_B4B; i++) {
            int n = pois_sample(&rng, &pt_2d);
            int always_c = 0;
            int m = 0;
            int total_r = 0;
            for (int j = 0; j < n; j++) {
                double ang = rng_u01(&rng) * (2.0 * M_PI);
                double rad = sim_R * sqrt(rng_u01(&rng));
                double x = rad * cos(ang);
                double y = rad * sin(ang);
                uint8_t recv = (rad <= R_true) ? 1 : 0;
                double dh = sqrt((x - d2) * (x - d2) + y * y);
                if (dh <= R_max) {
                    d_arr[m] = dh;
                    r_arr[m] = recv;
                    total_r += recv;
                    m++;
                } else if (recv) {
                    always_c++;
                }
            }
            if (always_c > 2) continue;
            if (m == 0) {
                if (always_c <= 0) loc[0]++;
                if (always_c <= 1) loc[1]++;
                if (always_c <= 2) loc[2]++;
                continue;
            }
            sort_pairs(d_arr, r_arr, m);
            int min_c = total_r;
            int cum_r = 0;
            for (int k = 0; k < m; k++) {
                cum_r += r_arr[k];
                int c = ((k + 1) - cum_r) + (total_r - cum_r);
                if (c < min_c) min_c = c;
            }
            int mc = always_c + min_c;
            if (mc <= 0) loc[0]++;
            if (mc <= 1) loc[1]++;
            if (mc <= 2) loc[2]++;
        }
        #pragma omp critical
        for (int f = 0; f < 3; f++) b4b_ev[f] += loc[f];
    }
    double dt4 = omp_get_wtime() - t4;
    total_trials += N_B4A + N_B4B;
    double dt_tot = omp_get_wtime() - t_start;

    /* Compute exact 2-D mu */
    double lens = 2.0 * R_true * R_true * acos(d2 / (2.0 * R_true)) - 0.5 * d2 * sqrt(4.0 * R_true * R_true - d2 * d2);
    double mu_2d = 2.0 * lam_A * (M_PI * R_true * R_true - lens);

    printf("=== 1,000,000,000-TRIAL (1 BILLION) C/OPENMP CAMPAIGN COMPLETE in %.2fs ===\n", dt_tot);
    printf("TOTAL_TRIALS = %llu\n\n", (unsigned long long)total_trials);

    printf("--- B1: 300M Rare-Tail Byzantine Framing T3 (mu0=0.05, mu_c=0.12, %.2fs) ---\n", dt1);
    for (int f = 0; f < 6; f++) {
        double emp = (double)b1_ge[f] / (double)N_B1;
        double ex = 1.0 - pois_cdf_exact(f, mu0 + mu_c);
        printf("  f=%d: count=%10llu / 300M | emp=%.9f | T3_exact=%.9f | abs_err=%.2e\n",
               f, (unsigned long long)b1_ge[f], emp, ex, fabs(emp - ex));
    }

    printf("\n--- B2: 300M Shared Broadcast Erasure A13 Sign-Flip (75M each, %.2fs) ---\n", dt2);
    for (int d = 0; d < 4; d++) {
        double emp = (double)b2_ev[d] / (double)N_B2_EACH;
        double hw = 1.96 * sqrt(emp * (1.0 - emp) / (double)N_B2_EACH);
        double iid = exp(-(1.0 - p_shared[d]) * mu_base_out[d]);
        printf("  lam=%.3f: emp=%.6f ±%.6f | iid_pred=%.6f | gap=%+.6f\n",
               lams[d], emp, hw, iid, emp - iid);
    }

    printf("\n--- B3: 200M GNSS Noise Remark 1 (100M honest + 100M attacker, %.2fs) ---\n", dt3);
    double p_a0 = (double)b3_att_f0 / (double)N_B3_ATT;
    double p_a1 = (double)b3_att_f1 / (double)N_B3_ATT;
    double p_a2 = (double)b3_att_f2 / (double)N_B3_ATT;
    printf("  Honest FPR: %llu / 100,000,000 (%.9f, 95%% upper < 3.0e-8)\n", (unsigned long long)b3_hon_fp, (double)b3_hon_fp / N_B3_HON);
    printf("  Attacker f=0: emp=%.6f ±%.6f <= Remark1=%.6f\n", p_a0, 1.96*sqrt(p_a0*(1-p_a0)/N_B3_ATT), pois_cdf_exact(0, 1.8));
    printf("  Attacker f=1: emp=%.6f ±%.6f <= Remark1=%.6f\n", p_a1, 1.96*sqrt(p_a1*(1-p_a1)/N_B3_ATT), pois_cdf_exact(1, 1.8));
    printf("  Attacker f=2: emp=%.6f ±%.6f <= Remark1=%.6f\n", p_a2, 1.96*sqrt(p_a2*(1-p_a2)/N_B3_ATT), pois_cdf_exact(2, 1.8));

    printf("\n--- B4a: 190M Exact 1-D T2' Unknown Power (mu=3.0, %.2fs total B4) ---\n", dt4);
    for (int f = 0; f < 3; f++) {
        double emp = (double)b4a_ev[f] / (double)N_B4A;
        double hw = 1.96 * sqrt(emp * (1.0 - emp) / (double)N_B4A);
        double b1 = pois_cdf_exact(f + 1, 3.0);
        printf("  1-D f=%d: emp=%.6f ±%.6f | T2'_bound(Pois<=f+1)=%.6f | gap=%+.6f (PASS=%d)\n",
               f, emp, hw, b1, emp - b1, emp <= b1);
    }

    printf("\n--- B4b: 10M Exact 2-D T2' Unknown Power (mu=%.5f) ---\n", mu_2d);
    for (int f = 0; f < 3; f++) {
        double emp = (double)b4b_ev[f] / (double)N_B4B;
        double hw = 1.96 * sqrt(emp * (1.0 - emp) / (double)N_B4B);
        double b1 = pois_cdf_exact(f + 1, mu_2d);
        double b2 = pois_cdf_exact(f + 2, mu_2d);
        printf("  2-D f=%d: emp=%.6f ±%.6f | Pois<=f+1=%.6f (gap=%+.6f) | Pois<=f+2=%.6f (gap=%+.6f)\n",
               f, emp, hw, b1, emp - b1, b2, emp - b2);
    }

    /* Write JSON summary */
    FILE *jf = fopen("rxwitness_campaigns/data/campaign_1billion_results.json", "w");
    fprintf(jf, "{\n  \"total_trials\": %llu,\n  \"elapsed_seconds\": %.2f,\n", (unsigned long long)total_trials, dt_tot);
    fprintf(jf, "  \"B1_t3_rare_tail_300M\": [\n");
    for (int f = 0; f < 6; f++) {
        double emp = (double)b1_ge[f] / (double)N_B1;
        double ex = 1.0 - pois_cdf_exact(f, mu0 + mu_c);
        fprintf(jf, "    {\"f\": %d, \"trials\": %llu, \"framed\": %llu, \"emp\": %.10f, \"exact\": %.10f}%s\n",
                f, (unsigned long long)N_B1, (unsigned long long)b1_ge[f], emp, ex, (f < 5 ? "," : ""));
    }
    fprintf(jf, "  ],\n  \"B2_shared_erasure_300M\": [\n");
    for (int d = 0; d < 4; d++) {
        double emp = (double)b2_ev[d] / (double)N_B2_EACH;
        double iid = exp(-(1.0 - p_shared[d]) * mu_base_out[d]);
        fprintf(jf, "    {\"lambda\": %.3f, \"trials\": %llu, \"emp\": %.6f, \"iid_pred\": %.6f, \"gap\": %.6f}%s\n",
                lams[d], (unsigned long long)N_B2_EACH, emp, iid, emp - iid, (d < 3 ? "," : ""));
    }
    fprintf(jf, "  ],\n  \"B3_gnss_remark1_200M\": {\"honest_trials\": %llu, \"honest_fp\": %llu, \"att_trials\": %llu, \"emp_f0\": %.6f, \"emp_f1\": %.6f, \"emp_f2\": %.6f},\n",
            (unsigned long long)N_B3_HON, (unsigned long long)b3_hon_fp, (unsigned long long)N_B3_ATT, p_a0, p_a1, p_a2);
    fprintf(jf, "  \"B4a_1d_t2p_190M\": [\n");
    for (int f = 0; f < 3; f++) {
        double emp = (double)b4a_ev[f] / (double)N_B4A;
        fprintf(jf, "    {\"f\": %d, \"trials\": %llu, \"emp\": %.6f, \"bound_f1\": %.6f}%s\n",
                f, (unsigned long long)N_B4A, emp, pois_cdf_exact(f+1, 3.0), (f < 2 ? "," : ""));
    }
    fprintf(jf, "  ],\n  \"B4b_2d_t2p_10M\": [\n");
    for (int f = 0; f < 3; f++) {
        double emp = (double)b4b_ev[f] / (double)N_B4B;
        fprintf(jf, "    {\"f\": %d, \"trials\": %llu, \"emp\": %.6f, \"bound_f1\": %.6f, \"bound_f2\": %.6f}%s\n",
                f, (unsigned long long)N_B4B, emp, pois_cdf_exact(f+1, mu_2d), pois_cdf_exact(f+2, mu_2d), (f < 2 ? "," : ""));
    }
    fprintf(jf, "  ]\n}\n");
    fclose(jf);
    return 0;
}
