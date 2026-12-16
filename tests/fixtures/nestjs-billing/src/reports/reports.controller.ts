import {Controller, Get, Post, Query} from '@nestjs/common';
import {DataSource} from 'typeorm';
import {DiscountService} from '../pricing/discount.service';

@Controller('reports')
export class ReportsController {
    constructor(
        private readonly dataSource: DataSource,
        private readonly discounts: DiscountService,
    ) {
    }

    @Get('revenue')
    async revenue(@Query('month') month: string) {
        const rows = await this.dataSource.query(
            'SELECT amount_cents, refunded FROM invoices WHERE month = $1',
            [month],
        );
        let total = 0;
        for (const row of rows) {
            if (row.refunded) continue;
            total += this.discounts.apply(row.amount_cents);
        }
        return {month, total, tier: total > 1_000_000 ? 'enterprise' : 'standard'};
    }

    @Post('black-friday')
    blackFriday() {
        this.discounts.startCampaign(0.3);
        return {ok: true};
    }
}
