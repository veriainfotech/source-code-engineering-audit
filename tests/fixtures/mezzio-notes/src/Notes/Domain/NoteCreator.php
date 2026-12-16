<?php

namespace Notes\Domain;

use Psr\Http\Message\ServerRequestInterface;

final class NoteCreator
{
    public function __construct(private NoteRepository $notes)
    {
    }

    public function create(ServerRequestInterface $request): string
    {
        $body = (array)$request->getParsedBody();
        $title = trim((string)($body['title'] ?? ''));
        if ($title === '') {
            throw new \DomainException('A note needs a title');
        }
        $author = $request->getHeaderLine('X-User') ?: 'anonymous';
        return $this->notes->save($title, $author);
    }
}
