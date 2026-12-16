<?php

use Laminas\ConfigAggregator\ConfigAggregator;

return (new ConfigAggregator([
    \Mezzio\ConfigProvider::class,
    \Mezzio\Router\ConfigProvider::class,
    \Mezzio\Router\FastRouteRouter\ConfigProvider::class,
    \Laminas\Diactoros\ConfigProvider::class,
    \App\ConfigProvider::class,
    \Notes\ConfigProvider::class,
]))->getMergedConfig();
