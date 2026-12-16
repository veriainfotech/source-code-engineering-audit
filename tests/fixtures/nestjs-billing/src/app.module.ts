import {Module} from '@nestjs/common';
import {TypeOrmModule} from '@nestjs/typeorm';
import {BillingModule} from './billing/billing.module';
import {HealthModule} from './health/health.module';
import {PricingModule} from './pricing/pricing.module';
import {ReportsModule} from './reports/reports.module';
import {UsersModule} from './users/users.module';

@Module({
    imports: [
        TypeOrmModule.forRoot({type: 'postgres', autoLoadEntities: true}),
        PricingModule,
        UsersModule,
        BillingModule,
        ReportsModule,
        HealthModule,
    ],
})
export class AppModule {
}
