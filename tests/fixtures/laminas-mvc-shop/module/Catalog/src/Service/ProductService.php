<?php

namespace Catalog\Service;

use Catalog\Repository\ProductRepositoryInterface;

class ProductService
{
    public function __construct(private ProductRepositoryInterface $repository)
    {
    }

    public function listAvailable(): array
    {
        return $this->repository->findInStock();
    }

    public function priceOf(int $productId): int
    {
        return $this->repository->findPrice($productId);
    }
}
