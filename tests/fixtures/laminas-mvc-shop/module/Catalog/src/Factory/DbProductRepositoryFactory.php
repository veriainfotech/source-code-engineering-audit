<?php

namespace Catalog\Factory;

use Catalog\Repository\DbProductRepository;
use Laminas\Db\Adapter\AdapterInterface;
use Psr\Container\ContainerInterface;

class DbProductRepositoryFactory
{
    public function __invoke(ContainerInterface $c): DbProductRepository
    {
        return new DbProductRepository($c->get(AdapterInterface::class));
    }
}
