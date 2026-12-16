import {Injectable} from '@nestjs/common';

@Injectable()
export class DiscountService {
    private campaignRate = 0;

    startCampaign(rate: number) {
        this.campaignRate = rate;
    }

    apply(cents: number): number {
        return Math.round(cents * (1 - this.campaignRate));
    }
}
