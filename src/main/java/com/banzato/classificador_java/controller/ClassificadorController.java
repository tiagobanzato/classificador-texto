package com.banzato.classificador_java.controller;

import com.banzato.classificador_java.service.ClassificadorService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/classificar")
@CrossOrigin(origins = "*")
public class ClassificadorController {

    @Autowired
    private ClassificadorService service;

    @PostMapping
    public String classificar(@RequestBody String texto) {
        // Remove aspas extras que o Spring adiciona
        texto = texto.replace("\"", "");
        return service.classificar(texto);
    }
}