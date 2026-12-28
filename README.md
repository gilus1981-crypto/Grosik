# Grosik (GRK) Core

**Grosik (GRK)** is an open-source, decentralized peer-to-peer cryptocurrency inspired by the smallest denomination of the Polish currency (1 grosz). Built on a proven Proof-of-Work (PoW) architecture, Grosik provides fast, low-cost, and accessible digital micro-transactions without central authorities or intermediaries.

## Coin Specifications

* **Coin Name:** Grosik
* **Ticker:** GRK
* **Consensus:** Proof-of-Work (PoW)
* **Algorithm:** SHA-256
* **Block Reward:** 10 GRK
* **Maximum Supply:** 4,200,000 GRK
* **Block Target Spacing:** `60`
* **Subsidy Halving Interval:** `210000` blocks
* **Default P2P Port:** `18444`
* **Default RPC Port:** `8332`
* **License:** MIT Open Source

## Official Links

* **Website & Mining Pool:** https://duckdns.org
* **Source Code:** https://github.com

## Building from Source (Ubuntu / Linux)

    ./autogen.sh
    ./configure
    make -j$(nproc)

## Running a Node

Create a configuration file `~/.grosik/grosik.conf` (or `~/.bitcoin/bitcoin.conf`):

    server=1
    daemon=1
    rpcuser=your_rpc_user
    rpcpassword=your_strong_rpc_password
    rpcallowip=127.0.0.1

## License

Grosik Core is released under the terms of the MIT license. See [COPYING](COPYING) for more information.
