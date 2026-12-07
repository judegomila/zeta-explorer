"""Merge: response at l <= 2600 from the every-multipole run, above from the sparser run. usage: 01b_merge_hybrid.py resp_planck resp_wide out"""
import sys, numpy as np
a = np.load(sys.argv[1]); b = np.load(sys.argv[2]); RL = b['RL'].copy(); RU = b['RU'].copy(); n = a['RL'].shape[1]; RL[:, :n] = a['RL']; RU[:, :n] = a['RU']
np.savez(sys.argv[3], ws=b['ws'], RL=RL, RU=RU, fid_lensed=b['fid_lensed'], fid_unlensed=b['fid_unlensed'])
