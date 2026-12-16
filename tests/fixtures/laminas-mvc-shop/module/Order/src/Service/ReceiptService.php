<?php

namespace Order\Service;

use Psr\Container\ContainerInterface;

class ReceiptService
{
    public function __construct(private ContainerInterface $container)
    {
    }

    public function build(int $customerId, int $totalCents): array
    {
        $db = $this->container->get(\Laminas\Db\Adapter\AdapterInterface::class);
        $customer = $db->query('SELECT email FROM customers WHERE id = ?', [$customerId])->current();
        $currency = $this->container->get('config')['shop']['currency'] ?? 'EUR';
        return ['to' => $customer['email'], 'total' => $totalCents, 'currency' => $currency];
    }
}
