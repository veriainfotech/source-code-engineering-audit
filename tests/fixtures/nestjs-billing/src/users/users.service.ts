import {forwardRef, Inject, Injectable} from '@nestjs/common';
import {BillingService} from '../billing/billing.service';

@Injectable()
export class UsersService {
    constructor(
        @Inject(forwardRef(() => BillingService))
        private readonly billing: BillingService,
    ) {
    }

    async deactivate(id: string) {
        await this.billing.cancelSubscriptions(id);
        return {id, active: false};
    }

    async emailFor(id: string): Promise<string> {
        return `${id}@example.test`;
    }
}
