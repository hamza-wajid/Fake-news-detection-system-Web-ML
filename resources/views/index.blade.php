<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="X-UA-Compatible" content="ie=edge">
    <title>Fake news detection system</title>
    <!-- Latest compiled and minified CSS -->
    <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.1/css/bootstrap.min.css">

    <!-- jQuery library -->
    <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.7.1/jquery.min.js"></script>

    <!-- Latest compiled JavaScript -->
    <script src="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.1/js/bootstrap.min.js"></script>
    <style>
        body {
            background-image: url('{{ asset('fnews.png') }}');
            background-size: cover;
        }

        #st {
            top: 17%;
            width: inherit;
            position: absolute;
            padding: 50px;
            color: white;
            clip-path: polygon(0 10%,
                    10% 0,
                    90% 0,
                    100% 10%,
                    100% 90%,
                    90% 100%,
                    10% 100%,
                    0% 90%,
                    0% 10%);
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(5px);
        }

        .result {
            padding: 20px;
            background: rgba(5, 5, 5, 0.2);
        }
    </style>
</head>

<body>
    <div class="container d-flex justify-center">
        <div id="st">
            <form action="{{ route('predict') }}" method="POST">
                @csrf
                <div class="form-group">
                    <label for="news">Enter News</label>
                    <textarea name="text" id="news" class="form-control" rows="10" cols="50"></textarea>
                    @if ($errors->has('text'))
                        <span style="color: red">{{ $errors->first('text') }}</span>
                    @endif
                </div>
                <button type="submit" class="btn btn-primary">Submit</button>
            </form>
            @if (session()->has('data'))
                <div class="row result">
                    @foreach (session('data') as $key => $value)
                        <div class="col-md-4">
                            <p><strong>{{ $key . ': ' }}</strong> {{ $value }}</p>
                        </div>
                    @endforeach
                </div>
            @endif
        </div>
    </div>
</body>

</html>
