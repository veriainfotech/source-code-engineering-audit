<?php

namespace Catalog\Repository;

use Laminas\Db\Adapter\AdapterInterface;

class DbProductRepository implements ProductRepositoryInterface
{
    public function __construct(private AdapterInterface $db)
    {
    }

    public function findInStock(): array
    {
        return iterator_to_array($this->db->query('SELECT id, name FROM products WHERE stock > 0', []));
    }

    public function findPrice(int $productId): int
    {
        $row = $this->db->query('SELECT price_cents FROM products WHERE id = ?', [$productId])->current();
        return (int)$row['price_cents'];
    }
}
