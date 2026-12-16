<?php

namespace Notes\Handler;

use Laminas\Diactoros\Response\JsonResponse;
use Notes\Domain\NoteCreator;
use Psr\Http\Message\ResponseInterface;
use Psr\Http\Message\ServerRequestInterface;
use Psr\Http\Server\RequestHandlerInterface;

final class CreateNoteHandler implements RequestHandlerInterface
{
    public function __construct(private NoteCreator $creator)
    {
    }

    public function handle(ServerRequestInterface $request): ResponseInterface
    {
        return new JsonResponse(['id' => $this->creator->create($request)], 201);
    }
}
