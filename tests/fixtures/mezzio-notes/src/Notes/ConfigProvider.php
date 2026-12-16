<?php
namespace Notes;

use Psr\Container\ContainerInterface;

class ConfigProvider
{
    public function __invoke(): array
    {
        return ['dependencies' => [
            'factories' => [
                Handler\CreateNoteHandler::class => fn (ContainerInterface $c) => new Handler\CreateNoteHandler(
                    $c->get(Domain\NoteCreator::class)
                ),
                Domain\NoteCreator::class => fn (ContainerInterface $c) => new Domain\NoteCreator(
                    $c->get(Domain\NoteRepository::class)
                ),
                Infrastructure\FileNoteRepository::class => fn () => new Infrastructure\FileNoteRepository('data/notes'),
            ],
            'aliases' => [
                Domain\NoteRepository::class => Infrastructure\FileNoteRepository::class,
            ],
        ]];
    }
}
