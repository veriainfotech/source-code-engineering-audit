<?php

namespace Catalog;

use Laminas\Router\Http\Literal;

return [
    'router' => ['routes' => [
        'products' => [
            'type' => Literal::class,
            'options' => [
                'route' => '/products',
                'defaults' => ['controller' => Controller\ProductController::class, 'action' => 'index'],
            ],
        ],
    ]],
    'controllers' => ['factories' => [
        Controller\ProductController::class => Factory\ProductControllerFactory::class,
    ]],
    'service_manager' => [
        'factories' => [
            Service\ProductService::class => Factory\ProductServiceFactory::class,
            Repository\DbProductRepository::class => Factory\DbProductRepositoryFactory::class,
        ],
        'aliases' => [
            Repository\ProductRepositoryInterface::class => Repository\DbProductRepository::class,
        ],
    ],
];
