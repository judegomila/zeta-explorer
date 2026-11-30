#!/bin/bash
# filter a build log: keep our own messages
awk '/^(✖|✔|⚠|ℹ) .*TwinLadder|^error|^warning: TwinLadder|^info: TwinLadder|BUILD-EXIT|CHANGED-UNDER|Build completed|UNIT|depends on axioms|CHECK|FORBIDDEN|OK:/{p=1} /^(ℹ|⚠|✔) \[[0-9]+\/[0-9]+\] Replayed/{p=0} /^warning: src|^info: src/{p=0} p' 
