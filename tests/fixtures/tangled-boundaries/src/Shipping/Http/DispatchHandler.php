<?php
declare(strict_types=1);

namespace Fulfilment\Shipping\Http;

use Fulfilment\Shipping\Domain\ShipmentPlanner;
use Laminas\Diactoros\Response\JsonResponse;
use Psr\Http\Message\ResponseInterface;
use Psr\Http\Message\ServerRequestInterface;
use Psr\Http\Server\RequestHandlerInterface;

final class DispatchHandler implements RequestHandlerInterface
{
    public function __construct(private ShipmentPlanner $planner)
    {
    }

    public function handle(ServerRequestInterface $request): ResponseInterface
    {
        $body = (array)$request->getParsedBody();
        return new JsonResponse($this->planner->plan((string)$body['sku'], (int)$body['qty']));
    }
}
