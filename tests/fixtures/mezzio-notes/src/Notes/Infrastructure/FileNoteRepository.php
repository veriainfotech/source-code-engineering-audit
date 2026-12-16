<?php

namespace Notes\Infrastructure;

use Notes\Domain\NoteRepository;

final class FileNoteRepository implements NoteRepository
{
    public function __construct(private string $directory)
    {
    }

    public function save(string $title, string $author): string
    {
        $id = bin2hex(random_bytes(8));
        file_put_contents("{$this->directory}/{$id}.json", json_encode(compact('title', 'author')));
        return $id;
    }
}
