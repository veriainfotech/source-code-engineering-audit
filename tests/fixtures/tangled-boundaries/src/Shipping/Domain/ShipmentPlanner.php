<?php
declare(strict_types=1);

namespace Fulfilment\Shipping\Domain;

use Fulfilment\Inventory\Domain\StockKeeper;

final class ShipmentPlanner
{
    public const PARCEL_LIMIT = 20;

    public function __construct(private StockKeeper $stock)
    {
    }

    public function plan(string $sku, int $qty): array
    {
        $this->stock->reserve($sku, $qty);
        return ['sku' => $sku, 'parcels' => (int)ceil($qty / self::PARCEL_LIMIT)];
    }
}
