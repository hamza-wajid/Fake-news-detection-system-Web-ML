<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Http;
use Illuminate\Support\Facades\Session;

class ApiController extends Controller
{
    public function index(){
        return view('index');
    }
    public function predict(Request $request)
    {
        $request->validate([
            'text' => 'required|string|min:50'
        ]);
        $text = $request->text;
        $apiEndpoint = 'http://127.0.0.1:5000/predict';

        $response = Http::post($apiEndpoint, [
            'text' => $text,
        ]);

        $prediction = $response->json();
        return redirect()->back()->with(['data'=> $prediction]);
    }
}
