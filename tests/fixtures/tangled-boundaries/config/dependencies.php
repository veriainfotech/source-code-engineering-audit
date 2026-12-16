<?php
use Fulfilment\Billing\Domain\InvoiceIssuer;
use Fulfilment\Inventory\Domain\StockKeeper;
use Fulfilment\Shipping\Domain\ShipmentPlanner;
use Fulfilment\Shipping\Http\DispatchHandler;

return ['factories' => [
    DispatchHandler::class => fn ($c) => new DispatchHandler($c->get(ShipmentPlanner::class)),
    ShipmentPlanner::class => fn ($c) => new ShipmentPlanner($c->get(StockKeeper::class)),
    StockKeeper::class => fn ($c) => new StockKeeper($c->get(\PDO::class), $c),
    InvoiceIssuer::class => fn ($c) => new InvoiceIssuer($c->get(\PDO::class)),
]];
