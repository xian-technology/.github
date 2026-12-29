<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/xian-technology/.github/main/profile/banner-dark.svg">
  <img src="https://raw.githubusercontent.com/xian-technology/.github/main/profile/banner-light.svg" alt="Smart contracts in plain Python. An open-source blockchain for applications you can read." width="100%">
</picture>

# Xian Technology

**Xian is an open-source blockchain for applications you can read.** Write
contracts in Python, test them with pytest and run them on a deterministic Rust
VM. Malachite consensus makes every committed block final.

[Website](https://xian.technology) · [Documentation](https://docs.xian.technology) · [Your first contract](https://docs.xian.technology/getting-started/first-contract.html) · [Interactive code map](https://xian-technology.github.io/xian-map/)

*Xian [ shee - ahn ]: an immortal or transcendent being in Taoist tradition.*

## A Token, Start to Finish

This is a complete contract. A failed `assert` rolls back every write of the call.

```python
balances = Hash(default_value=0)

@construct
def seed():
    balances[ctx.caller] = 1_000_000

@export
def transfer(amount: decimal, to: str):
    assert amount > 0, "Amount must be positive"
    assert balances[ctx.caller] >= amount, "Not enough balance"
    balances[ctx.caller] -= amount
    balances[to] += amount
```

## Why Xian

- **Code your whole team can review.** Contracts are ordinary-looking Python functions. Engineers, auditors and product people read the same rules the chain enforces.
- **Developers earn from usage.** By default, 30% of the fee for every successful paid call goes to the developers of the contracts it ran. Validators can change the split by vote.
- **Final means final.** A block commits when validators holding more than two thirds of voting power sign it. From then on it can't be reverted.
- **Costs you can predict.** Chi meters every operation. Simulate a call to see its cost before you sign.
- **Ready for post-quantum.** The Xian network will require ML-DSA-65 signatures for every account and every block.
- **Upgrades decided on-chain.** Validators vote on settings and protocol upgrades. Every node applies an approved change at the same height.

## Start Here

| I want to… | Start with |
| --- | --- |
| Learn and try smart contracts | The [contract docs](https://docs.xian.technology/smart-contracts/), the [playground](https://github.com/xian-technology/xian-playground-web), and [ready-made contracts](https://github.com/xian-technology/xian-contracts) |
| Build an application | The [Python SDK](https://github.com/xian-technology/xian-py) or [JavaScript / TypeScript SDK](https://github.com/xian-technology/xian-js) |
| Use a wallet | The wallet for [Chrome](https://github.com/xian-technology/xian-wallet-browser), [phones](https://github.com/xian-technology/xian-wallet-mobile), or the [terminal](https://github.com/xian-technology/xian-wallet-cli) |
| Run a local network | [xian-cli](https://github.com/xian-technology/xian-cli#local-networks), backed by [xian-stack](https://github.com/xian-technology/xian-stack) |
| Operate nodes on servers | The [node docs](https://docs.xian.technology/node/) and [xian-deploy](https://github.com/xian-technology/xian-deploy) |
| Work with AI assistants | [Agent skills](https://github.com/xian-technology/xian-ai-skills), [context guides](https://github.com/xian-technology/xian-ai-guides), and the [MCP server](https://github.com/xian-technology/xian-mcp-server) |
| Contribute across repositories | The [workspace guide](https://github.com/xian-technology/xian-meta/blob/main/docs/WORKSPACE.md) and the [interactive map](https://xian-technology.github.io/xian-map/) |

## Network Status

The current codebase has no active public mainnet or public testnet. Start with
a local network. A public network requires an accepted launch manifest; see the
[mainnet launch plan](https://github.com/xian-technology/xian-meta/blob/main/docs/MAINNET_LAUNCH_PLAN.md)
and [compiler/runtime readiness](https://github.com/xian-technology/xian-meta/blob/main/docs/COMPILER_RUNTIME_LAUNCH_STATUS.md).

The DEX, DAO and stable protocol contracts are not finished products yet. Their
READMEs say what is still missing before production use.

Earlier public networks belong to the `xian.org` ecosystem and are not a default
target for these repositories.

## Repositories

<table>
  <tbody>
    <tr><th colspan="2" align="left">Core Protocol</th></tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-abci">xian-abci</a></td>
      <td>Node software: the application that executes blocks, the Rust consensus node built on Malachite, and the indexing, metrics and snapshot services around them</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-contracting">xian-contracting</a></td>
      <td>Contract compiler, native Rust VM, and a local test harness that runs contracts the way validators do</td>
    </tr>
  </tbody>
  <tbody>
    <tr><th colspan="2" align="left">Node Operations</th></tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-cli">xian-cli</a></td>
      <td>Command line for operators: start local networks, prepare nodes, check their health, and send queries and transactions</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-configs">xian-configs</a></td>
      <td>Network definitions: one manifest per network, and the contracts and allocations that make up its genesis</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-stack">xian-stack</a></td>
      <td>Builds the signed node image and runs local validator networks, with the test suites that qualify a release</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-deploy">xian-deploy</a></td>
      <td>Ansible playbooks that verify signed node images and run, upgrade and check them on Linux hosts</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-governance-web">xian-governance-web</a></td>
      <td>Web console where validators review proposals, create new ones and vote with their wallet; anyone can read along</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-migration">xian-migration</a></td>
      <td>Offline rehearsal tool for moving a legacy chain to the archived V1 setup; new networks do not need it</td>
    </tr>
  </tbody>
  <tbody>
    <tr><th colspan="2" align="left">SDKs and Developer Tools</th></tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-py">xian-py</a></td>
      <td>Python SDK, synchronous and asynchronous: read state, send transactions, deploy contracts and follow events</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-js">xian-js</a></td>
      <td>JavaScript / TypeScript SDK: node client, wallet connection, DEX swap planning and helpers for web apps</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-linter">xian-linter</a></td>
      <td>Checks contracts before deployment with the network's own Rust compiler, plus PyFlakes-style warnings; command line, HTTP service and Python package</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-playground-web">xian-playground-web</a></td>
      <td>Try contracts in the browser without a node, wallet or account; the compiler and VM run as WebAssembly</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-ide-web">xian-ide-web</a></td>
      <td>Browser IDE to write, check, simulate and deploy contracts on a real network with your wallet</td>
    </tr>
  </tbody>
  <tbody>
    <tr><th colspan="2" align="left">Wallets</th></tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-wallet-browser">xian-wallet-browser</a></td>
      <td>Extension for Chrome and other Chromium browsers: hold accounts, send and swap tokens, approve requests from websites</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-wallet-mobile">xian-wallet-mobile</a></td>
      <td>Phone wallet, built for Android first with iOS supported; connects to websites through WalletConnect</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-wallet-cli">xian-wallet-cli</a></td>
      <td>Terminal wallet for people and AI agents: an agent prepares a transaction, the owner approves it or sets limits</td>
    </tr>
  </tbody>
  <tbody>
    <tr><th colspan="2" align="left">Contract Standards and Examples</th></tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-xips">xian-xips</a></td>
      <td>Standards for tokens, permits, streaming, wrapped tokens, NFTs and names, each with a specification, reference implementation and tests</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-contracts">xian-contracts</a></td>
      <td>Library of reusable contracts, such as a name service, staking, payment streams and lotteries, with documentation, tests and pinned hashes</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-hub-web">xian-hub-web</a></td>
      <td>Xian Hub, the contract catalog: search packages, read the source, compare versions and download verified releases</td>
    </tr>
  </tbody>
  <tbody>
    <tr><th colspan="2" align="left">AI and Agents</th></tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-mcp-server">xian-mcp-server</a></td>
      <td>Local MCP and HTTP server that lets AI assistants read the chain, search Xian Hub, quote DEX trades and, if allowed, sign transactions</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-ai-guides">xian-ai-guides</a></td>
      <td>Two files to upload to any LLM: a contract writing guide and the GraphQL schema for indexed chain data</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-ai-skills">xian-ai-skills</a></td>
      <td>Skills for coding agents such as Claude Code and Codex: contracts, SDK, nodes, wallets, DEX, NFTs and more</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-intentkit">xian-intentkit</a></td>
      <td>Fork of IntentKit, a self-hosted team of AI agents, extended with Xian skills</td>
    </tr>
  </tbody>
  <tbody>
    <tr><th colspan="2" align="left">Applications, Protocols, and Integrations</th></tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-dex">xian-dex</a></td>
      <td>Decentralized exchange: the market maker contracts and the SnakX web app for traders and liquidity providers</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-dex-automation">xian-dex-automation</a></td>
      <td>Trades on the DEX by fixed rules when prices change; starts in dry-run mode and comes with an admin page</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-nft">xian-nft</a></td>
      <td>NFT contracts, the PixelSnek marketplace to draw, mint and trade, and a client that mints image files</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-dao">xian-dao</a></td>
      <td>Shared treasuries governed by votes: the contracts and the website to create and run a DAO</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-stable-protocol">xian-stable-protocol</a></td>
      <td>Stable token backed by collateral vaults, with savings, liquidation and a reserve module; a reference implementation</td>
    </tr>
    <tr>
      <td nowrap><a href="https://docs.xian.technology/products/bridge">xian-bridge</a></td>
      <td>Moves tokens between Solana and Xian; the source is private, the link opens the user guide</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-tg-bot">xian-tg-bot</a></td>
      <td>Telegram bot for balances, tips, prices, DEX trades and lotteries; every command is a plugin, so you can add your own</td>
    </tr>
  </tbody>
  <tbody>
    <tr><th colspan="2" align="left">Documentation and Organization</th></tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-docs-web">xian-docs-web</a></td>
      <td>Source of the documentation at docs.xian.technology</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-technology-web">xian-technology-web</a></td>
      <td>Source of the website at xian.technology</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-map">xian-map</a></td>
      <td>Interactive map of the codebase: what each repository does and how the parts connect</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-meta">xian-meta</a></td>
      <td>Repository inventory, shared conventions, cross-repository designs and launch planning</td>
    </tr>
    <tr>
      <td nowrap><a href="https://github.com/xian-technology/xian-tg-sticker">xian-tg-sticker</a></td>
      <td>30 animated Telegram stickers starring Ronin, the Xian snake</td>
    </tr>
  </tbody>
</table>

## Contributing and Community

Use the [workspace guide](https://github.com/xian-technology/xian-meta/blob/main/docs/WORKSPACE.md)
to find the owning repository, then follow its README and contribution guidance.
For vulnerabilities, follow the [security policy](https://github.com/xian-technology/.github/blob/main/SECURITY.md).

[Telegram](https://t.me/xian_technology) · [X](https://x.com/xian_technology)

The `xian.org` community also meets on [Telegram](https://t.me/xian_network) and
[Discord](https://discord.gg/8W9ZMxUYuA).
