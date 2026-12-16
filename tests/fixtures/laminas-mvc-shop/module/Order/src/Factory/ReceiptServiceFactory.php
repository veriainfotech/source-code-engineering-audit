<?php

namespace Order\Factory;

use Order\Service\ReceiptService;
use Psr\Container\ContainerInterface;

class ReceiptServiceFactory
{
    public function __invoke(ContainerInterface $c): ReceiptService
    {
        return new ReceiptService($c);
    }
}
