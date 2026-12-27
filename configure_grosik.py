with open("src/validation.cpp", "r") as f:
    val = f.read()
val = val.replace("CAmount nSubsidy = 50 * COIN;", "CAmount nSubsidy = 10000 * COIN;")
with open("src/validation.cpp", "w") as f:
    f.write(val)

with open("src/chainparams.cpp", "r") as f:
    cp = f.read()

cp = cp.replace(
    'const char* pszTimestamp = "The Times 03/Jan/2009 Chancellor on brink of second bailout for banks";',
    'const char* pszTimestamp = "26/Dec/2026 Start sieci kryptowaluty Grosik";'
)
cp = cp.replace(
    'CreateGenesisBlock(pszTimestamp, genesisOutputScript, nTime, nNonce, nBits, nVersion, 50 * COIN);',
    'CreateGenesisBlock(pszTimestamp, genesisOutputScript, nTime, nNonce, nBits, nVersion, 10000 * COIN);'
)

old_main_genesis = """        genesis = CreateGenesisBlock(1231006505, 2083236893, 0x1d00ffff, 1, 50 * COIN);
        consensus.hashGenesisBlock = genesis.GetHash();
        assert(consensus.hashGenesisBlock == uint256S("0x000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f"));
        assert(genesis.hashMerkleRoot == uint256S("0x4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b"));"""

new_main_genesis = """        genesis = CreateGenesisBlock(1798291001, 253630413, 0x1d00ffff, 1, 10000 * COIN);
        consensus.hashGenesisBlock = genesis.GetHash();
        assert(consensus.hashGenesisBlock == uint256S("0x000000002996425482e5e0c3892f981d1bbc2d37fb005b1f5316abe34423b763"));
        assert(genesis.hashMerkleRoot == uint256S("0x08569cf4033ca304a68d5dd74c8256552968dfadce129280dc568b26b1c53587"));"""

assert old_main_genesis in cp, "Nie znaleziono bloku genesis w chainparams.cpp"
cp = cp.replace(old_main_genesis, new_main_genesis)

cp = cp.replace("pchMessageStart[0] = 0xf9;\n        pchMessageStart[1] = 0xbe;\n        pchMessageStart[2] = 0xb4;\n        pchMessageStart[3] = 0xd9;",
                "pchMessageStart[0] = 0x47;\n        pchMessageStart[1] = 0x52;\n        pchMessageStart[2] = 0x4b;\n        pchMessageStart[3] = 0x01;")
cp = cp.replace("nDefaultPort = 8333;", "nDefaultPort = 18444;")
cp = cp.replace("consensus.nPowTargetSpacing = 10 * 60;", "consensus.nPowTargetSpacing = 60;")
cp = cp.replace("base58Prefixes[PUBKEY_ADDRESS] = std::vector<unsigned char>(1,0);", "base58Prefixes[PUBKEY_ADDRESS] = std::vector<unsigned char>(1,38);")

import re
cp = re.sub(r'vSeeds\.emplace_back\([^)]+\);', '', cp)

with open("src/chainparams.cpp", "w") as f:
    f.write(cp)

print("SUKCES: Parametry sieci Grosik (GRK) zostaly zapisane!")
