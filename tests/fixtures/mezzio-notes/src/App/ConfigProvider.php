<?php
namespace App;

use Psr\Container\ContainerInterface;
use Psr\Http\Message\ResponseFactoryInterface;

class ConfigProvider
{
    public function __invoke(): array
    {
        return ['dependencies' => ['factories' => [
            Handler\HealthHandler::class => fn (ContainerInterface $c) => new Handler\HealthHandler(
                $c->get(ResponseFactoryInterface::class)
            ),
            Middleware\ApiKeyMiddleware::class => fn (ContainerInterface $c) => new Middleware\ApiKeyMiddleware(
                $c->get(ResponseFactoryInterface::class),
                $c->get('config')['api_key'] ?? ''
            ),
        ]]];
    }
}
