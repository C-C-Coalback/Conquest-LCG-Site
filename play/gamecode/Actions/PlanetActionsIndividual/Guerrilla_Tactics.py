async def guerrilla_tactics(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if secondary_player.check_if_units_present(chosen_planet):
        target_planet = self.get_planet_given_pos(chosen_planet)
        secondary_player.spend_resources(min(target_planet.get_resources(), secondary_player.resources))
        cards_to_discard = min(target_planet.get_cards(), len(secondary_player.cards))
        self.action_object.misc_target_planet = chosen_planet
        await self.send_update_message(target_planet.get_name() + " targeted for Guerrilla Tactics!")
        if cards_to_discard > 0:
            self.action_object.action_chosen = "Guerrilla Tactics Discard"
            self.action_object.misc_counter = cards_to_discard
            self.action_object.player_with_action = secondary_player.name_player
        else:
            self.action_object.action_chosen = "Guerrilla Tactics Move"
            self.action_object.chosen_first_card = False
            self.action_object.misc_target_unit = (-1, -1)
