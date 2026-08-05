<?php
// Punto de lectura opcional para XAMPP/PHP. No guarda datos ni expone credenciales.
header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');
readfile(__DIR__ . '/../data/dashboard_data.json');
?>
