<?php
declare(strict_types=1);

namespace Fulfilment\Inventory\Domain;

use Fulfilment\Billing\Domain\InvoiceIssuer;
use PDO;
use Psr\Container\ContainerInterface;

final class StockKeeper
{
    public function __construct(private PDO $pdo, private ContainerInterface $container)
    {
    }

    public function reserve(string $sku, int $qty): void
    {
        $stmt = $this->pdo->prepare('UPDATE stock SET reserved = reserved + :q WHERE sku = :s');
        $stmt->execute(['q' => $qty, 's' => $sku]);
        $this->container->get(InvoiceIssuer::class)->issueFor($sku, $qty);
    }

    public function importFromSupplierCsv(string $path): int
    {
        $n = 0;
        foreach (file($path) as $line) {
            [$sku, $qty] = str_getcsv($line);
            $this->pdo->prepare('INSERT INTO stock (sku, qty) VALUES (?, ?)')->execute([$sku, $qty]);
            $n++;
        }
        return $n;
    }

    public function emailLowStockReport(string $to): void
    {
        $rows = $this->pdo->query('SELECT sku FROM stock WHERE qty < 5')->fetchAll();
        mail($to, 'Low stock', implode("\n", array_column($rows, 'sku')));
    }

    public function renderWarehouseLabelPdf(string $sku): string
    {
        return shell_exec('label-printer --sku ' . escapeshellarg($sku)) ?? '';
    }

    public function syncPricesFromErp(): void
    {
        $ch = curl_init(getenv('ERP_URL') . '/prices');
        curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
        foreach (json_decode(curl_exec($ch), true) as $p) {
            $this->pdo->prepare('UPDATE stock SET price = ? WHERE sku = ?')->execute([$p['price'], $p['sku']]);
        }
    }
}
