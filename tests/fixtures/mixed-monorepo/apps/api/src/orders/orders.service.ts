import {Injectable} from '@nestjs/common';

@Injectable()
export class OrdersService {
    private readonly orders: { id: string; cents: number }[] = [];

    list() {
        return this.orders;
    }

    record(id: string, cents: number) {
        this.orders.push({id, cents});
    }
}
