<?php
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
const RPC = 'https://sepolia.base.org';
const TOKEN = '0x1Ef45ceBD38765bc37933eBd9DDC150577dBaa6a';
const WALLETS = ['deployer'=>'0x3697940a64ef8283f0eDF7E113ab91733a196A56','treasury'=>'0x28d79036b84375CaAd107A1554BAc28d0Cd7e085'];
function rpc(string $method, array $params): string {
    $ch = curl_init(RPC);
    curl_setopt_array($ch,[CURLOPT_POST=>true,CURLOPT_RETURNTRANSFER=>true,CURLOPT_TIMEOUT=>12,CURLOPT_HTTPHEADER=>['Content-Type: application/json'],CURLOPT_POSTFIELDS=>json_encode(['jsonrpc'=>'2.0','id'=>1,'method'=>$method,'params'=>$params],JSON_THROW_ON_ERROR)]);
    $raw=curl_exec($ch);
    if ($raw===false || curl_getinfo($ch,CURLINFO_HTTP_CODE)!==200) throw new RuntimeException('RPC unavailable');
    $data=json_decode($raw,true,512,JSON_THROW_ON_ERROR);
    if (!isset($data['result']) || !is_string($data['result']) || !preg_match('/^0x[0-9a-f]+$/i',$data['result'])) throw new RuntimeException('Invalid RPC result');
    return $data['result'];
}
function units(string $hex): string {
    $n='0';
    foreach(str_split(substr($hex,2)) as $digit) {
        $n=bcadd(bcmul($n,'16',0),(string)hexdec($digit),0);
    }
    return bcdiv($n,'1000000000000000000',18);
}
try {
    if (rpc('eth_chainId',[])!=='0x14a34') throw new RuntimeException('Wrong network');
    $block=rpc('eth_blockNumber',[]);
    $wallets=[];
    foreach(WALLETS as $role=>$address) {
        $wallets[$role]=['address'=>$address,'eth'=>units(rpc('eth_getBalance',[$address,$block])),'kuz'=>units(rpc('eth_call',[['to'=>TOKEN,'data'=>'0x70a08231'.str_pad(substr($address,2),64,'0',STR_PAD_LEFT)],$block]))];
    }
    echo json_encode(['chain_id'=>84532,'block'=>$block,'contract'=>TOKEN,'wallets'=>$wallets,'supply'=>units(rpc('eth_call',[['to'=>TOKEN,'data'=>'0x18160ddd'],$block]))],JSON_THROW_ON_ERROR);
} catch(Throwable $e) {
    http_response_code(503);
    echo '{"error":"Wallet data unavailable"}';
}
