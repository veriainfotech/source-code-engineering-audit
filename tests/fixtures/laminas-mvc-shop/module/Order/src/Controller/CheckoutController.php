<?php

namespace Order\Controller;

use Laminas\Db\Adapter\AdapterInterface;
use Laminas\Mvc\Controller\AbstractActionController;
use Laminas\View\Model\JsonModel;
use Order\Service\ReceiptService;

class CheckoutController extends AbstractActionController
{
    public function __construct(
        private AdapterInterface $db,
        private ReceiptService   $receipts,
    )
    {
    }

    public function placeAction(): JsonModel
    {
        $customerId = (int)$this->params()->fromPost('customer_id');
        $productId = (int)$this->params()->fromPost('product_id');
        $qty = (int)$this->params()->fromPost('qty');

        $product = $this->db->query('SELECT price_cents, stock FROM products WHERE id = ?', [$productId])->current();
        if ($product['stock'] < $qty) {
            return new JsonModel(['error' => 'out_of_stock']);
        }

        $total = $product['price_cents'] * $qty;
        if ($qty >= 10) {
            $total = (int)round($total * 0.9);
        }

        $this->db->query('UPDATE products SET stock = stock - ? WHERE id = ?', [$qty, $productId]);
        $this->db->query('INSERT INTO orders (customer_id, total_cents) VALUES (?, ?)', [$customerId, $total]);

        return new JsonModel(['receipt' => $this->receipts->build($customerId, $total)]);
    }
}
