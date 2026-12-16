<?php
return function ($app): void {
    $app->post('/shipments', \Fulfilment\Shipping\Http\DispatchHandler::class, 'shipments.dispatch');
};
