<?php

namespace Notes\Domain;

interface NoteRepository
{
    public function save(string $title, string $author): string;
}
