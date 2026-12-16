<?php
declare(strict_types=1);
function units(string $hex): string {
    if (!preg_match('/^0x[0-9a-f]{1,64}$/i', $hex)) {
        throw new InvalidArgumentException('Invalid uint256');
    }
    $n = '0';
    foreach (str_split(substr($hex, 2)) as $digit) {
        $carry = hexdec($digit);
        $next = '';
        for ($i = strlen($n)-1; $i >= 0; --$i) {
            $v = ((int)$n[$i])*16+$carry;
            $next = ($v % 10).$next;
            $carry = intdiv($v,10);
        }
        $n = ($carry ? (string)$carry : '').$next;
        $n = ltrim($n,'0') ?: '0';
    }
    $n = str_pad($n,19,'0',STR_PAD_LEFT);
    return substr($n,0,-18).'.'.substr($n,-18);
}
