import {forwardRef, Inject, Injectable} from '@nestjs/common';
import {UsersService} from '../users/users.service';

@Injectable()
export class BillingService {
    constructor(
        @Inject(forwardRef(() => UsersService))
        private readonly users: UsersService,
    ) {
    }

    async cancelSubscriptions(userId: string) {
        const email = await this.users.emailFor(userId);
        return {userId, notified: email};
    }
}
