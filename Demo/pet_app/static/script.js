document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('petForm');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        const data = {
            owner_email: document.getElementById('owner_email').value,
            dog_breed: document.getElementById('dog_breed').value,
            age: parseInt(document.getElementById('age').value)
        };

        const response = await fetch('/add_pet', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });

        const result = await response.json();
        document.getElementById('response').innerText = result.message;
        form.reset();
    });
});
const recordForm = document.getElementById('recordForm');
if (recordForm) {
    recordForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const data = {
            pet_id: parseInt(document.getElementById('pet_id').value),
            past_disease: document.getElementById('past_disease').value,
            vaccination: document.getElementById('vaccination').value,
            last_checkup_date: document.getElementById('last_checkup_date').value
        };

        const response = await fetch('/add_record', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });

        const result = await response.json();
        document.getElementById('response').innerText = result.message;
        recordForm.reset();
    });
}

