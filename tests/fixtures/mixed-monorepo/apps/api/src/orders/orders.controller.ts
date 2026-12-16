import {BadRequestException, Body, Controller, Get, Post} from '@nestjs/common';
import Stripe from 'stripe';
import {OrdersService} from './orders.service';

@Controller('orders')
export class OrdersController {
    private readonly stripe = new Stripe(process.env.STRIPE_KEY!);

    constructor(private readonly orders: OrdersService) {
    }

    @Get()
    list() {
        return this.orders.list();
    }

    @Post()
    async create(@Body() body: { items: { cents: number; qty: number }[]; country: string }) {
        let cents = body.items.reduce((sum, i) => sum + i.cents * i.qty, 0);
        if (cents < 500) throw new BadRequestException('Minimum order is 5.00');
        if (body.country === 'DE') cents = Math.round(cents * 1.19);
        else if (body.country === 'FR') cents = Math.round(cents * 1.2);
        const intent = await this.stripe.paymentIntents.create({amount: cents, currency: 'eur'});
        this.orders.record(intent.id, cents);
        return {id: intent.id, cents};
    }
}
