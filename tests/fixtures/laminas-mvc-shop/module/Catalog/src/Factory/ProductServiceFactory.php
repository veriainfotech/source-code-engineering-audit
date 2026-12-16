<?php

namespace Catalog\Factory;

use Catalog\Repository\ProductRepositoryInterface;
use Catalog\Service\ProductService;
use Psr\Container\ContainerInterface;

class ProductServiceFactory
{
    public function __invoke(ContainerInterface $c): ProductService
    {
        return new ProductService($c->get(ProductRepositoryInterface::class));
    }
}
