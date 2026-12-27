import re

with open("src/chainparams.cpp", "r") as f:
    cp = f.read()

cp = re.sub(
    r'consensus\.nMinimumChainWork = uint256S\("0x[0-9a-fA-F]+"\);',
    'consensus.nMinimumChainWork = uint256S("0x00");',
    cp
)
cp = re.sub(
    r'consensus\.defaultAssumeValid = uint256S\("0x[0-9a-fA-F]+"\);',
    'consensus.defaultAssumeValid = uint256S("0x00");',
    cp
)

with open("src/chainparams.cpp", "w") as f:
    f.write(cp)

print("SUKCES: Blokady synchronizacji wyzerowane!")
