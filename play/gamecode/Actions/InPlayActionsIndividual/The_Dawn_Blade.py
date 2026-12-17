async def the_dawn_blade(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        og_pla, og_pos = self.action_object.misc_target_unit
        if og_pla == planet_pos:
            card = primary_player.cards_in_reserve[og_pla][og_pos]
            if player_owning_card.attach_card(card, planet_pos, unit_pos):
                del primary_player.cards_in_reserve[og_pla][og_pos]
                self.action_cleanup()
