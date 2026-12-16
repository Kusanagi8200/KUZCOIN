<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>KUZCOIN / WALLET MANAGER</title>
<style>
@font-face{font-family:Anta;src:url('assets/fonts/Anta-Regular.ttf') format('truetype');font-weight:400;font-style:normal;font-display:swap}
/* KUZAI.ORG-VS2 style.css blob 0d5ed974a0a91b7653a5a233d7889a8c29058972: steps 58, 82, 87, 102, 103, 146. Local assets only. */
:root{--bg-main:#000;--text-main:#fff;--text-soft:#d8d8d8;--text-dim:#8f8f8f;--border-soft:rgba(255,255,255,.16);--border-strong:rgba(255,255,255,.34);--transition-fast:180ms ease}
*{box-sizing:border-box}
body{margin:0;background:#000;color:#fff;font-family:Anta,"Arial Narrow",Arial,sans-serif;letter-spacing:.02em}
a,button,select{font:inherit;color:inherit}a{text-decoration:none}
.site-shell{width:90vw;max-width:1760px;margin:auto;padding:24px 0 40px}
.site-header{display:grid;grid-template-columns:132px minmax(0,1fr) 132px;align-items:center;height:118px;padding:14px 22px;border-block:1px solid #fff;margin-bottom:28px}
.brand img{width:112px;height:auto;display:block}
.header-title{text-align:center}.header-title h1{margin:0;font-size:clamp(2.05rem,3.05vw,3.65rem);line-height:1;letter-spacing:-.035em;font-weight:400}
.header-title .meta{margin:6px 0 0;color:#fff;font-size:clamp(.58rem,.76vw,.86rem);letter-spacing:.18em}
.network-banner{margin:38px 0;background:#fff;color:#000;text-align:center;padding:4px 12px;font-size:clamp(1rem,1.65vw,2rem);text-transform:uppercase;transition:background 300ms ease,color 260ms ease}
.network-banner:hover{background:#000;color:#fff}
.meta,.muted{color:var(--text-dim);font-size:.9rem;letter-spacing:.08em}
button,select,.button{display:inline-flex;align-items:center;justify-content:center;min-height:42px;padding:0 18px;border:1px solid var(--border-soft);background:transparent;cursor:pointer;letter-spacing:.1em;transition:background var(--transition-fast),color var(--transition-fast),border-color var(--transition-fast)}
button:hover,.button:hover{background:#fff;color:#000;border-color:#fff}
select option{background:#000;color:#fff}
button:disabled{opacity:.5;cursor:wait}button:focus-visible,a:focus-visible,summary:focus-visible,select:focus-visible{outline:2px solid #fff;outline-offset:3px}
.panel{min-width:0;padding:16px 0 24px;border-bottom:1px solid var(--border-soft)}
.panel h2{margin:0 0 12px;font-size:clamp(1.33rem,2.31vw,2.8rem);font-weight:400;letter-spacing:-.05em}
.panel p{line-height:1.5;overflow-wrap:anywhere}
.amount{display:block;font-size:clamp(1.5rem,2.7vw,3.2rem);font-weight:400;overflow-wrap:anywhere;margin:6px 0 16px}
.address{color:var(--text-soft);overflow-wrap:anywhere;font-size:1rem}
.actions{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:32px}
.grid .panel{border-bottom:0}
.wallet-menu{margin-top:42px}
.wallet-menu>details{border-bottom:1px solid var(--border-soft)}
summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:68px;font-size:clamp(1.33rem,2.31vw,2.8rem);letter-spacing:-.05em;position:relative;isolation:isolate;overflow:hidden;transition:color 260ms ease,letter-spacing 300ms ease}
summary::-webkit-details-marker{display:none}
summary::before{content:"";position:absolute;inset:0;background:#fff;z-index:-1;transform:scaleX(0);transform-origin:center;transition:transform 340ms ease}
summary::after{content:"+";padding-right:12px;font-size:.9em}
details[open]>summary::after{content:"-"}
summary:hover,summary:focus-visible{color:#000;letter-spacing:-.035em}
summary:hover::before,summary:focus-visible::before{transform:scaleX(1)}
.wallet-menu .panel{border-bottom:0;padding:12px 18px 24px}
.wallet-menu .panel>details>summary{font-size:1rem;min-height:42px}
.site-footer{margin:48px 0 12px;text-align:center}
.site-footer__inner{position:relative;isolation:isolate;overflow:hidden;background:#fff;color:#000;border-block:1px solid var(--border-soft);transition:color 260ms ease}
.site-footer__inner::before{content:"";position:absolute;inset:0;z-index:-1;background:#000;transform:scaleX(0);transition:transform 340ms ease}
.site-footer__inner:hover{color:#fff;border-color:#fff}
.site-footer__inner:hover::before{transform:scaleX(1)}
.site-footer__text{margin:0;padding:3px 24px;font-weight:700;font-size:clamp(1rem,1.22vw,1.34rem);line-height:1.2;letter-spacing:.12em}
.footer-links{font-size:.85rem;margin:12px 0}.footer-links a:hover{text-decoration:underline}
#copy-status{min-height:1.4em;color:var(--text-soft)}
@media(max-width:980px){.site-header{grid-template-columns:108px minmax(0,1fr) 108px}.brand img{width:88px}.header-title h1{font-size:clamp(1.65rem,3.8vw,3rem)}.grid{grid-template-columns:1fr;gap:0}}
@media(max-width:600px){.site-shell{width:92vw;padding-top:18px}.site-header{grid-template-columns:68px minmax(0,1fr);height:auto;min-height:100px;padding:14px 0;gap:14px}.brand img{width:68px}.header-title{text-align:left}.header-title h1{font-size:clamp(1.35rem,5vw,2.2rem)}summary{min-height:50px;font-size:clamp(1rem,4.2vw,1.4rem)}.wallet-menu .panel{padding-inline:0}.site-footer__text{font-size:.78rem;padding:3px 10px}.site-footer{margin-top:30px}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important}}
/* Compact application typography, based on the official site subitem scale. */
body{font-size:clamp(.875rem,1.05vw,1.0625rem)}
.panel h2,summary{font-size:clamp(1.05rem,1.62vw,1.96rem)}
.amount{font-size:clamp(1.1rem,1.89vw,2.24rem)}
.grid .panel h2{font-size:clamp(1rem,1.4vw,1.65rem)}
.network-banner{font-size:clamp(.9rem,1.15vw,1.4rem);margin:28px 0}
.summary-copy{display:grid;gap:6px;min-width:0;padding:10px 0}
.summary-title{display:block}
.feature-description{display:block;color:var(--text-soft);font-size:clamp(.82rem,1.05vw,1.16rem);font-weight:400;line-height:1.45;letter-spacing:.025em;white-space:normal;overflow-wrap:anywhere;margin:0 0 10px}
.summary-copy .feature-description{margin:0}
summary:hover .feature-description,summary:focus-visible .feature-description{color:#222}
summary::after{flex-shrink:0}
.wallet-menu{margin-top:24px}
.wallet-menu .panel{padding-block:8px 16px}
.wallet-menu .panel>details>summary{font-size:1rem}
button,select,.button{font-size:.875rem;min-height:36px;padding-inline:12px}
@media(max-width:600px){.panel h2,summary{font-size:clamp(1rem,3.8vw,1.4rem)}.feature-description{font-size:.82rem}}
</style></head><body><div class="site-shell">
<header class="site-header"><div class="brand"><img src="assets/img/kuz_network_logo_transparent.png" alt="THE KUZ NETWORK" width="112" height="86" style="object-fit:contain;display:block"></div><div class="header-title"><h1>KUZCOIN / WALLET MANAGER</h1><p class="meta">A KUZ NETWORK SOLUTION / V2.2</p></div><span aria-hidden="true"></span></header>
<div class="network-banner">BASE SEPOLIA / TESTNET / CHAIN ID 84532 / READ-ONLY</div>
<main><section class="panel" id="dashboard"><h2>TOTAL SUPPLY</h2><p class="feature-description">Read the total KUZ supply directly from the token contract on Base Sepolia. Refresh balances to request a new blockchain snapshot.</p><strong class="amount" id="supply">Unavailable</strong><p id="status" role="status">Loading...</p><button id="refresh">REFRESH BALANCES</button></section>
<div class="wallet-menu"><details open><summary><span class="summary-copy"><span class="summary-title">WALLETS / BALANCES</span><span class="feature-description">Inspect the deployer and treasury balances at the same blockchain block. ETH pays network fees; KUZ is the project token. Copy addresses or exact balances using the buttons.</span></span></summary><section class="grid" id="wallets" aria-label="Wallet balances"></section></details>
<details><summary><span class="summary-copy"><span class="summary-title">TRANSACTIONS</span><span class="feature-description">Open the public BaseScan history for either wallet to inspect transactions and their status.</span></span></summary><section class="panel" id="transactions"><div class="actions" id="history"></div><details><summary><span class="summary-copy"><span class="summary-title">TRANSFERS</span><span class="feature-description">Transfers require transaction signing and test ETH for network fees. Signing is disabled in this release.</span></span></summary><p>Read-only mode: no transaction can be submitted from this interface.</p></details></section></details>
<details><summary><span class="summary-copy"><span class="summary-title">SMART CONTRACT</span><span class="feature-description">Inspect the deployed KUZ token address and its 18-decimal precision. Open BaseScan to review public contract data.</span></span></summary><section class="panel" id="contract"><p>KUZAI Coin / KUZ / 18 decimals</p><p class="address" id="contract-address">Unavailable</p><div class="actions" id="contract-actions"></div></section></details>
<details><summary><span class="summary-copy"><span class="summary-title">MONITORING</span><span class="feature-description">Check the snapshot block, last successful refresh and RPC connectivity. Unavailable balances are cleared when a refresh fails.</span></span></summary><section class="panel" id="monitoring"><p id="block">Snapshot block: unavailable</p><p id="updated">Last successful refresh: unavailable</p><p id="rpc">RPC: pending</p></section></details>
<details><summary><span class="summary-copy"><span class="summary-title">SETTINGS</span><span class="feature-description">Choose a periodic balance refresh every 30, 60 or 120 seconds, or keep automatic refresh off.</span></span></summary><section class="panel" id="settings"><label for="interval">AUTO REFRESH </label><select id="interval"><option value="0">OFF</option><option value="30">30 seconds</option><option value="60">60 seconds</option><option value="120">120 seconds</option></select><p class="muted">Balances retain full decimal precision. Display removes trailing zeroes.</p></section></details></div><p id="copy-status" role="status"></p></main>
<footer class="site-footer"><div class="site-footer__inner"><p class="site-footer__text">THE KUZ NETWORK - @2026 / BUILD LOCAL / KEEP CONTROL / OWN THE STACK</p></div><p class="footer-links"><a href="https://kuzai.org/" rel="noreferrer">KUZAI.ORG</a> / <a href="https://github.com/Kusanagi8200/KUZCOIN" rel="noreferrer">GITHUB / KUZCOIN</a></p></footer></div>
<script>
'use strict';
const el=id=>document.getElementById(id);
function node(tag,text,cls){const n=document.createElement(tag);n.textContent=text;if(cls)n.className=cls;return n}
function format(v){if(typeof v!=='string'||!/^\d+\.\d{18}$/.test(v))throw Error('Invalid amount');const [i,f]=v.split('.');const tail=f.replace(/0+$/,'');return i.replace(/\B(?=(\d{3})+(?!\d))/g,' ')+(tail?'.'+tail:'')}
function address(v){if(typeof v!=='string'||!/^0x[0-9a-f]{40}$/i.test(v))throw Error('Invalid address');return v}
function link(label,v){const a=node('a',label,'button');a.href='https://sepolia.basescan.org/address/'+address(v);a.rel='noreferrer';return a}
function copy(label,v){const b=node('button',label);b.type='button';b.onclick=async()=>{try{await navigator.clipboard.writeText(v);el('copy-status').textContent='Copied: '+label}catch{el('copy-status').textContent='Clipboard unavailable'}};return b}
let busy=false,timer;
async function refresh(){if(busy)return;busy=true;el('refresh').disabled=true;el('status').textContent='Refreshing verified balances...';try{const r=await fetch('api.php',{cache:'no-store',signal:AbortSignal.timeout(90000)});if(!r.ok)throw Error();const d=await r.json();if(d.chain_id!==84532||!/^0x[0-9a-f]+$/i.test(d.block))throw Error();const cards=[],history=[];for(const role of ['deployer','treasury']){const w=d.wallets[role],a=address(w.address),card=node('article','','panel'),actions=node('div','','actions');card.append(node('h2',role.toUpperCase()),node('p',role==='deployer'?'Account used to deploy the token contract and pay deployment fees.':'Account holding the initial KUZ supply. ETH is needed for future outgoing transactions.','feature-description'),node('p',a,'address'),node('span','ETH / GAS','meta'),node('strong',format(w.eth)+' ETH','amount'),node('span','KUZ / TOKEN','meta'),node('strong',format(w.kuz)+' KUZ','amount'));actions.append(copy('COPY ADDRESS',a),copy('COPY ETH',w.eth),copy('COPY KUZ',w.kuz));card.append(actions);cards.push(card);history.push(link(role.toUpperCase()+' / BASESCAN',a))}const total=format(d.supply),contract=address(d.contract);el('wallets').replaceChildren(...cards);el('history').replaceChildren(...history);el('supply').textContent=total+' KUZ';el('contract-address').textContent=contract;el('contract-actions').replaceChildren(copy('COPY CONTRACT',contract),link('BASESCAN',contract));el('block').textContent='Snapshot block: '+BigInt(d.block).toString()+' / '+d.block;el('updated').textContent='Last successful refresh: '+new Date().toLocaleString();el('rpc').textContent='RPC: connected';el('status').textContent='Verified snapshot / read-only'}catch{el('status').textContent='RPC unavailable. No verified current balances.';el('rpc').textContent='RPC: unavailable';el('wallets').replaceChildren();el('history').replaceChildren();el('contract-actions').replaceChildren();el('contract-address').textContent='Unavailable';el('supply').textContent='Unavailable';el('block').textContent='Snapshot block: unavailable'}finally{busy=false;el('refresh').disabled=false}}
el('refresh').onclick=refresh;el('interval').onchange=()=>{clearInterval(timer);const seconds=Number(el('interval').value);if(seconds)timer=setInterval(refresh,seconds*1000)};refresh();
</script></body></html>
