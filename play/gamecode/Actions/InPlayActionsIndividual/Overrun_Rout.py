async def overrun_rout(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
            og_pla, og_pos = self.action_object.misc_target_unit
            secondary_player.rout_unit(og_pla, og_pos)
            primary_player.resolve_played_any_event()
            self.action_cleanup()
