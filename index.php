<?php
// السماح لأي تطبيق بالوصول للبيانات (حل مشكلة الحظر)
header("Access-Control-Allow-Origin: *");
header("Access-Control-Allow-Methods: GET, POST, OPTIONS");
header("Content-Type: application/json");

$storageFile = "count.txt";

if (!file_exists($storageFile)) {
    file_put_contents($storageFile, "0");
}

$current = (int)file_get_contents($storageFile);
$current++;
file_put_contents($storageFile, $current);

echo json_encode([
    "code" => 1, 
    "data" => ["onlineCount" => $current]
]);
?>
