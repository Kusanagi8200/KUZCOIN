<?php
require __DIR__.'/../public/units.php';
foreach ([
 '0x0'=>'0.000000000000000000',
 '0x1'=>'0.000000000000000001',
 '0xde0b6b3a7640000'=>'1.000000000000000000',
 '0x'.str_repeat('f',64)=>'115792089237316195423570985008687907853269984665640564039457.584007913129639935'
] as $input=>$expected) {
 if (units($input)!==$expected) throw new RuntimeException('Conversion mismatch');
}
try { units('0xzz'); throw new RuntimeException('Invalid input accepted'); }
catch (InvalidArgumentException $e) {}
echo "PHP_UNITS=PASS\n";
