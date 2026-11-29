async def viorla_sept(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    defense_battery = False
    for i in range(len(primary_player.attachments_at_planet[chosen_planet])):
        if primary_player.attachments_at_planet[chosen_planet][i].get_ability() == "Defense Battery":
            defense_battery = True
    if not defense_battery:
        card = self.preloaded_find_card("Defense Battery")
        primary_player.add_attachment_to_planet(chosen_planet, card)
        primary_player.headquarters[unit_pos].counter += 1
        if primary_player.headquarters[unit_pos].counter > 2:
            primary_player.sacrifice_card_in_hq(unit_pos)
        self.delete_reaction()
