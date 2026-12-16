<?php

namespace Catalog\Repository;

interface ProductRepositoryInterface
{
    public function findInStock(): array;

    public function findPrice(int $productId): int;
}
