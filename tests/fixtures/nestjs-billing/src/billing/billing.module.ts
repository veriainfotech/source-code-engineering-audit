import {forwardRef, Module} from '@nestjs/common';
import {UsersModule} from '../users/users.module';
import {BillingService} from './billing.service';

@Module({
    imports: [forwardRef(() => UsersModule)],
    providers: [BillingService],
    exports: [BillingService],
})
export class BillingModule {
}
