
      const display = document.getElementById('display');

      function appendNum(num) {
        if (display.value === '0') display.value = '';
        display.value += num;
      }

      function appendOp(op) {
        display.value += ' ' + op + ' ';
      }

      function clearDisplay() {
        display.value = '0';
      }

      function deleteLast() {
        display.value = display.value.trim();
        if (display.value.length > 1) {
          display.value = display.value.slice(0, -1);
        } else {
          display.value = '0';
        }
      }

      function calculate() {
        try {
          display.value = eval(display.value);
        } catch {
          display.value = 'Error';
        }
      }
    