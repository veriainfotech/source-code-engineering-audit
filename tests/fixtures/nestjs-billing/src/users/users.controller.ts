import {Controller, Delete, Param} from '@nestjs/common';
import {UsersService} from './users.service';

@Controller('users')
export class UsersController {
    constructor(private readonly users: UsersService) {
    }

    @Delete(':id')
    deactivate(@Param('id') id: string) {
        return this.users.deactivate(id);
    }
}
