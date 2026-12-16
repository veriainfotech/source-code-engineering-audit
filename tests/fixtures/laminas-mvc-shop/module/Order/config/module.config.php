<?php

namespace Order;

use Laminas\Router\Http\Literal;

return [
    'router' => ['routes' => [
        'checkout' => [
            'type' => Literal::class,
            'options' => [
                'route' => '/checkout',
                'defaults' => ['controller' => Controller\CheckoutController::class, 'action' => 'place'],
            ],
        ],
    ]],
    'controllers' => ['factories' => [
        Controller\CheckoutController::class => Factory\CheckoutControllerFactory::class,
    ]],
    'service_manager' => ['factories' => [
        Service\ReceiptService::class => Factory\ReceiptServiceFactory::class,
    ]],
];
