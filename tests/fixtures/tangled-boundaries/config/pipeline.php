<?php
return function ($app): void {
    $app->pipe(\Laminas\Stratigility\Middleware\ErrorHandler::class);
    $app->pipe(\Mezzio\Router\Middleware\RouteMiddleware::class);
    $app->pipe(\Mezzio\Router\Middleware\DispatchMiddleware::class);
    $app->pipe(\Mezzio\Handler\NotFoundHandler::class);
};
