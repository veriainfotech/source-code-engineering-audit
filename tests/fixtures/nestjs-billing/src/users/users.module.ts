import {forwardRef, Module} from '@nestjs/common';
import {BillingModule} from '../billing/billing.module';
import {UsersController} from './users.controller';
import {UsersService} from './users.service';

@Module({
    imports: [forwardRef(() => BillingModule)],
    controllers: [UsersController],
    providers: [UsersService],
    exports: [UsersService],
})
export class UsersModule {
}
