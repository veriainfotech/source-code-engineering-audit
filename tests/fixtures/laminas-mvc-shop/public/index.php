<?php
chdir(dirname(__DIR__));
require 'vendor/autoload.php';
Laminas\Mvc\Application::init(require 'config/application.config.php')->run();
