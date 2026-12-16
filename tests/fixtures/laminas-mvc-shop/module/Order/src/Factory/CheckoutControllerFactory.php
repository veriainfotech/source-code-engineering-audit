<?php

namespace Order\Factory;

use Laminas\Db\Adapter\AdapterInterface;
use Order\Controller\CheckoutController;
use Order\Service\ReceiptService;
use Psr\Container\ContainerInterface;

class CheckoutControllerFactory
{
    public function __invoke(ContainerInterface $c): CheckoutController
    {
        return new CheckoutController($c->get(AdapterInterface::class), $c->get(ReceiptService::class));
    }
}
