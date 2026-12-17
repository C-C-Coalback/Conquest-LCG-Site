async def zodiacs_fury(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    warlord_pla = primary_player.get_planet_of_warlord()
    if warlord_pla < 0:
        await self.send_update_message("Cancelling action; warlord is not at a planet.")
        self.action_cleanup()
    elif game_update_string[1] == primary_player.number:
        if warlord_pla != planet_pos:
            if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
                primary_player.move_unit_to_planet(planet_pos, unit_pos, warlord_pla)
                self.action_cleanup()
