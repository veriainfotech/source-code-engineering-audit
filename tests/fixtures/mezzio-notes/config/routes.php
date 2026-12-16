<?php

use Mezzio\Application;
use Mezzio\MiddlewareFactory;
use Psr\Container\ContainerInterface;

return function (Application $app, MiddlewareFactory $factory, ContainerInterface $container): void {
    $app->get('/health', \App\Handler\HealthHandler::class, 'health');
    $app->post('/notes', \Notes\Handler\CreateNoteHandler::class, 'notes.create');
};
