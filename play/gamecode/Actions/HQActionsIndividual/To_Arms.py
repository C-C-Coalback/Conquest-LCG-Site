async def to_arms(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if player_owning_card.get_card_type_given_pos(-2, unit_pos) == "Support":
        if not player_owning_card.get_ready_given_pos(-2, unit_pos):
            if player_owning_card.get_ability_given_pos(planet_pos, unit_pos) == "Reveal The Blade":
                primary_player.discard_card_at_random()
                primary_player.discard_card_at_random()
            player_owning_card.ready_given_pos(-2, unit_pos)
            primary_player.resolve_played_any_event()
            self.action_cleanup()
