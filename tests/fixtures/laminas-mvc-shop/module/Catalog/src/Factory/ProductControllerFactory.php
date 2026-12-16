<?php

namespace Catalog\Factory;

use Catalog\Controller\ProductController;
use Catalog\Service\ProductService;
use Psr\Container\ContainerInterface;

class ProductControllerFactory
{
    public function __invoke(ContainerInterface $c): ProductController
    {
        return new ProductController($c->get(ProductService::class));
    }
}
