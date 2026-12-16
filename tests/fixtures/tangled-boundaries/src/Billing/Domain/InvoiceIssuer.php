<?php
declare(strict_types=1);

namespace Fulfilment\Billing\Domain;

use Fulfilment\Shipping\Domain\ShipmentPlanner;
use PDO;

final class InvoiceIssuer
{
    public function __construct(private PDO $pdo)
    {
    }

    public function issueFor(string $sku, int $qty): void
    {
        $parcels = (int)ceil($qty / ShipmentPlanner::PARCEL_LIMIT);
        $this->pdo->prepare('INSERT INTO invoices (sku, shipping_cents) VALUES (?, ?)')
            ->execute([$sku, $parcels * 495]);
    }
}
