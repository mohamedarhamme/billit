$(document).ready(function() {
    function updateTotals() {
        let subtotal = 0;
        $('#productsTable tbody tr').each(function() {
            let price = parseFloat($(this).find('.price').val()) || 0;
            let qty = parseInt($(this).find('.quantity').val()) || 0;
            let total = price * qty;
            $(this).find('.total').val(total.toFixed(2));
            subtotal += total;
        });
        $('#subtotal').val(subtotal.toFixed(2));
        let gst = $('#gstToggle').is(':checked') ? subtotal * 0.18 : 0;
        $('#gst_amount').val(gst.toFixed(2));
        let discountType = $('select[name="discount_type"]').val();
        let discountValue = parseFloat($('input[name="discount_value"]').val()) || 0;
        let discount = 0;
        if (discountType === 'percent') {
            discount = subtotal * (discountValue / 100);
        } else {
            discount = discountValue;
        }
        $('#discount_display').val(discount.toFixed(2));
        let grandTotal = subtotal + gst - discount;
        $('#grand_total').val(grandTotal.toFixed(2));
    }
    $('#productsTable').on('input', '.price, .quantity', updateTotals);
    $('#gstToggle, select[name="discount_type"], input[name="discount_value"]').on('change input', updateTotals);
    $('#addRow').click(function() {
        let row = `<tr>
            <td><input type="text" name="product_name[]" class="form-control product-autocomplete" autocomplete="off" required></td>
            <td><input type="number" name="product_price[]" class="form-control price" min="0" value="0" required></td>
            <td><input type="number" name="product_quantity[]" class="form-control quantity" min="1" value="1" required></td>
            <td><input type="text" name="product_total[]" class="form-control total" value="0" readonly></td>
            <td><button type="button" class="btn btn-danger btn-sm remove-row">Remove</button></td>
        </tr>`;
        $('#productsTable tbody').append(row);
    });
    // Autocomplete for product name and autofill price
    $(document).on('input', '.product-autocomplete', function() {
        let $input = $(this);
        let query = $input.val();
        if (query.length < 1) return;
        let datalistId = $input.attr('list');
        if (!datalistId) {
            datalistId = 'datalist-' + Math.random().toString(36).substr(2, 9);
            $input.attr('list', datalistId);
            $input.after('<datalist id="'+datalistId+'"></datalist>');
        }
        $.get('/products/autocomplete/', {q: query}, function(data) {
            let list = data.products || [];
            let $datalist = $('#' + datalistId);
            $datalist.empty();
            list.forEach(function(p) {
                $datalist.append('<option value="'+p.name+'" data-price="'+p.price+'">'+p.name+' (₹'+p.price+')</option>');
            });
        });
    });
    // Autofill price when product selected
    $(document).on('change', '.product-autocomplete', function() {
        let $input = $(this);
        let val = $input.val();
        let $datalist = $('#' + $input.attr('list'));
        let price = null;
        $datalist.find('option').each(function() {
            if ($(this).val() === val) {
                price = $(this).data('price');
            }
        });
        if (price !== null && price !== undefined && price !== '') {
            $input.closest('tr').find('.price').val(price).trigger('input');
        }
    });
    // Autofill product name if price is entered (reverse lookup)
    $(document).on('change', '.price', function() {
        let $input = $(this);
        let price = $input.val();
        let $row = $input.closest('tr');
        let $nameInput = $row.find('.product-autocomplete');
        let datalistId = $nameInput.attr('list');
        if (datalistId) {
            let $datalist = $('#' + datalistId);
            $datalist.find('option').each(function() {
                if ($(this).data('price') == price) {
                    $nameInput.val($(this).val());
                }
            });
        }
    });

    // Customer autocomplete for both name and phone (shared datalist)
    function ensureCustomerDatalist() {
        let datalistId = 'customer-datalist-main';
        if ($('#' + datalistId).length === 0) {
            $('#customer_name').attr('list', datalistId).after('<datalist id="'+datalistId+'"></datalist>');
            $('#customer_phone').attr('list', datalistId);
        }
        return datalistId;
    }
    $(document).on('input', '.customer-autocomplete', function() {
        let query = $(this).val();
        if (query.length < 1) return;
        let datalistId = ensureCustomerDatalist();
        $.get('/customers/autocomplete/', {q: query}, function(data) {
            let list = data.customers || [];
            let $datalist = $('#' + datalistId);
            $datalist.empty();
            list.forEach(function(c) {
                $datalist.append('<option value="'+c.name+'" data-phone="'+c.phone+'">'+c.name+' ('+c.phone+')</option>');
                $datalist.append('<option value="'+c.phone+'" data-name="'+c.name+'">'+c.name+' ('+c.phone+')</option>');
            });
        });
    });
    // Autofill the other field when one is selected
    function syncCustomerFields() {
        let datalistId = ensureCustomerDatalist();
        let $datalist = $('#' + datalistId);
        let name = $('#customer_name').val();
        let phone = $('#customer_phone').val();
        // If name changed, update phone
        let $optionByName = $datalist.find('option[value="'+name+'"]');
        if ($optionByName.length && $optionByName.data('phone')) {
            $('#customer_phone').val($optionByName.data('phone'));
        }
        // If phone changed, update name
        let $optionByPhone = $datalist.find('option[value="'+phone+'"]');
        if ($optionByPhone.length && $optionByPhone.data('name')) {
            $('#customer_name').val($optionByPhone.data('name'));
        }
    }
    $(document).on('change', '#customer_name', syncCustomerFields);
    $(document).on('change', '#customer_phone', syncCustomerFields);
    $('#productsTable').on('click', '.remove-row', function() {
        $(this).closest('tr').remove();
        updateTotals();
    });
    
    // Keyboard Shortcut: Spacebar to Add New Product Row
    $(document).on('keydown', function(e) {
        if (e.code === 'Space') {
            if (e.target.tagName === 'INPUT' && (e.target.type === 'text' || e.target.type === 'checkbox' || e.target.type === 'search')) {
                return;
            }
            e.preventDefault();
            $('#addRow').click();
            $('#productsTable tbody tr:last-child .product-autocomplete').focus();
        }
    });

    updateTotals();
});
