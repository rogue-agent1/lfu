#!/usr/bin/env python3
"""LFU cache. Commands from stdin: get <key>, put <key> <val>."""
import sys, collections
class LFU:
    def __init__(self,cap):
        self.cap,self.min_f=cap,0
        self.key_val,self.key_freq={},{}
        self.freq_keys=collections.defaultdict(collections.OrderedDict)
    def get(self,k):
        if k not in self.key_val: return -1
        f=self.key_freq[k]; del self.freq_keys[f][k]
        if not self.freq_keys[f] and f==self.min_f: self.min_f+=1
        self.key_freq[k]=f+1; self.freq_keys[f+1][k]=None
        return self.key_val[k]
    def put(self,k,v):
        if self.cap<=0: return
        if k in self.key_val: self.key_val[k]=v; self.get(k); return
        if len(self.key_val)>=self.cap:
            ek=next(iter(self.freq_keys[self.min_f]))
            del self.freq_keys[self.min_f][ek]; del self.key_val[ek]; del self.key_freq[ek]
        self.key_val[k]=v; self.key_freq[k]=1; self.freq_keys[1][k]=None; self.min_f=1
cap=int(sys.argv[1]) if len(sys.argv)>1 else 3
c=LFU(cap)
for line in sys.stdin:
    p=line.split()
    if p[0]=='get': print(c.get(p[1]))
    elif p[0]=='put': c.put(p[1],p[2]); print(f"set {p[1]}={p[2]}")
