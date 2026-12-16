<?php

namespace Catalog\Controller;

use Catalog\Service\ProductService;
use Laminas\Mvc\Controller\AbstractActionController;
use Laminas\View\Model\JsonModel;

class ProductController extends AbstractActionController
{
    public function __construct(private ProductService $products)
    {
    }

    public function indexAction(): JsonModel
    {
        return new JsonModel(['items' => $this->products->listAvailable()]);
    }
}
