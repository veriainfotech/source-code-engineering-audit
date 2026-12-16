<?php
$config = require __DIR__ . '/config.php';
$dependencies = $config['dependencies'];
$dependencies['services']['config'] = $config;
return new \Laminas\ServiceManager\ServiceManager($dependencies);
