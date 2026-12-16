import {Global, Module} from '@nestjs/common';
import {DiscountService} from './discount.service';

@Global()
@Module({
    providers: [DiscountService],
    exports: [DiscountService],
})
export class PricingModule {
}
